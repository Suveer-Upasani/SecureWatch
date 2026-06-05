import os
import time
from watchdog.observers import Observer
from config.settings import WATCH_DIRECTORY, IGNORE_EXTENSIONS
from watcher.handlers import SourceCodeChangeHandler
from notifier.alerts import AlertSystem
from reports.report_generator import ReportGenerator
from rich.console import Console

console = Console()

class SecureWatchMonitor:
    def __init__(self):
        self.observer = Observer()
        self.handler = SourceCodeChangeHandler()

    def start(self):
        console.print(f"[bold cyan]🔍 Initializing SecureWatch Monitor Engine...[/bold cyan]")
        console.print(f"[yellow]Tracking active file mutations inside directory: {WATCH_DIRECTORY}[/yellow]")
        
        # Initial full scan of existing files
        self._initial_scan()
        
        self.observer.schedule(self.handler, path=WATCH_DIRECTORY, recursive=True)
        self.observer.start()
        
        console.print("[bold green]🚀 Protection Active. Monitoring saves... Press Ctrl+C to stop.[/bold green]\n")
        try:
            while True:
                time.sleep(0.5)
        except KeyboardInterrupt:
            self.observer.stop()
            console.print("\n[bold red]🛑 SecureWatch Engine Terminated Cleanly.[/bold red]")
        
        self.observer.join()

    def _initial_scan(self):
        """Scan all existing files in WATCH_DIRECTORY at startup."""
        for root, _, files in os.walk(WATCH_DIRECTORY):
            for fname in files:
                file_path = os.path.join(root, fname)
                _, ext = os.path.splitext(file_path)
                # Reuse ignore logic from handler
                if ext in IGNORE_EXTENSIONS or "findings.json" in file_path or "securewatch.log" in file_path:
                    continue
                # Scan file
                findings = self.handler.scanner.scan_file(file_path)
                if findings:
                    for finding in findings:
                        AlertSystem.trigger_critical_alert(finding)
                        ReportGenerator.append_finding(finding)
                else:
                    AlertSystem.log_success(os.path.basename(file_path))
