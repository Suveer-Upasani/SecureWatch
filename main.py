import os
import threading
from watcher.monitor import SecureWatchMonitor
from dashboard.app import app as dashboard_app

def start_monitor():
    os.makedirs("./app", exist_ok=True)
    monitor = SecureWatchMonitor()
    monitor.start()

if __name__ == "__main__":
    # Start SecureWatch monitor in a daemon thread
    monitor_thread = threading.Thread(target=start_monitor, daemon=True)
    monitor_thread.start()
    # Run dashboard web UI
    dashboard_app.run(host='127.0.0.1', port=5010, debug=True)
