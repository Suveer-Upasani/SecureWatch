import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Path to monitor
WATCH_DIRECTORY = os.path.join(BASE_DIR, "app")

# Storage locations
REPORTS_FILE = os.path.join(BASE_DIR, "reports", "findings.json")
LOG_FILE = os.path.join(BASE_DIR, "logs", "securewatch.log")

# Files or extensions to explicitly skip
IGNORE_EXTENSIONS = {'.log', '.json', '.txt'}
