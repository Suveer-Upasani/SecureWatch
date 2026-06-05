import os
import logging
from watchdog.events import FileSystemEventHandler
from config.settings import IGNORE_EXTENSIONS, LOG_FILE
from scanner.trufflehog_runner import TruffleHogRunner
from notifier.alerts import AlertSystem
from reports.report_generator import ReportGenerator

# Ensure system logging configuration is active
os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
logging.basicConfig(filename=LOG_FILE, level=logging.INFO, format='%(asctime)s - %(message)s')

class SourceCodeChangeHandler(FileSystemEventHandler):
    def __init__(self):
        self.scanner = TruffleHogRunner()

    def on_modified(self, event):
        # Ignore directory structural changes completely
        if event.is_directory:
            return

        file_path = event.src_path
        _, ext = os.path.splitext(file_path)

        # Ignore reports, configurations, or logs written by the app itself
        if ext in IGNORE_EXTENSIONS or "findings.json" in file_path or "securewatch.log" in file_path:
            return

        logging.info(f"File modified: {file_path}")
        
        # Execute underlying verification scan
        findings = self.scanner.scan_file(file_path)
        
        if findings:
            for finding in findings:
                AlertSystem.trigger_critical_alert(finding)
                ReportGenerator.append_finding(finding)
        else:
            AlertSystem.log_success(os.path.basename(file_path))
