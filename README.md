# SecureWatch 🛡️

**Real-Time Local Secret Detection Engine using Watchdog + TruffleHog**

SecureWatch continuously monitors a local source code directory for file changes. Whenever a developer saves or modifies a file, SecureWatch automatically runs a TruffleHog scan on the modified file and immediately alerts the developer in the terminal if potential credentials or API keys (such as AWS keys or OpenAI tokens) are exposed. It logs all findings to a structured JSON file and compiles a premium dark-themed HTML security report dashboard.

---

## 🚀 Features

- **Real-Time Monitoring**: Uses the Python `watchdog` library to capture file modification events instantly.
- **TruffleHog Integration**: Runs system-native `trufflehog filesystem` scans on individual files with high performance.
- **Console Alerts**: Uses the `rich` library to print clear, formatted terminal alert cards indicating leak severity, detector name, and snippets.
- **Low-Entropy Filtering**: Intelligently bypasses low-entropy strings (e.g., `password="admin123"`) to avoid alert spamming and false positives.
- **JSON Security Auditing**: Appends structured vulnerability findings into `reports/findings.json`.
- **Premium HTML Dashboard**: Automatically compiles a beautiful, modern, dark-themed responsive dashboard at `reports/report.html` highlighting total expositions, verified leaks, and details.

---

## 🛠️ Architecture

```text
Developer Saves File
          │
          ▼
     Watchdog (File System Event)
          │
          ▼
  Modified File Path
          │
          ▼
    TruffleHog Scan
          │
          ▼
     JSON Results
          │
 ┌────────┴─────────┐
 ▼                  ▼
No Secrets      Secrets Found
Detected          Detected
 │                  │
 ▼                  ▼
Log Success      Generate Console Alert Card
                 Store Finding in reports/findings.json
                 Update reports/report.html Dashboard
```

---

## 📂 Project Structure

```text
SecureWatch/
│
├── app/
│   ├── vulnerable_app.py
│   └── config.py
│
├── watcher/
│   ├── monitor.py
│   └── handlers.py
│
├── scanner/
│   └── trufflehog_runner.py
│
├── notifier/
│   └── alerts.py
│
├── reports/
│   ├── report_generator.py
│   ├── findings.json
│   └── report.html
│
├── logs/
│   └── securewatch.log
│
├── config/
│   └── settings.py
│
├── requirements.txt
│
├── main.py
│
└── README.md
```

---

## 📥 Installation

### Step 1: Install System Dependencies

`TruffleHog` must be installed on your system. Run one of the following commands:

```bash
# Using Homebrew (Recommended for macOS)
brew install trufflehog

# Or using Go (Alternative)
go install github.com/trufflesecurity/trufflehog/v3@latest
```

Verify it is accessible:

```bash
trufflehog --version
```

### Step 2: Clone & Set Up Python Virtual Environment

```bash
git clone https://github.com/yourusername/SecureWatch.git
cd SecureWatch
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## 🏃 Running SecureWatch

With your virtual environment active, start the SecureWatch daemon:

```bash
python main.py
```

This starts tracking file modification events inside the `app/` directory.

---

## 🧪 Verification Scenarios

Open a second terminal window or split layout inside your IDE to modify files in the `app/` sandbox.

### Test Scenario 1: AWS Secret Leak Validation
Open `app/config.py` and append mock AWS credentials:

```python
DEBUG = True
AWS_ACCESS_KEY="<insert AWS_ACCESS_KEY_PLACEHOLDER>"
AWS_SECRET_KEY="<insert AWS_SECRET_KEY_PLACEHOLDER>"
```

Save the file. You will see an immediate **SecureWatch Alert** card printed to the console monitoring stdout, and the leak details will be logged in `reports/findings.json` and rendered in the `reports/report.html` dashboard.

### Test Scenario 2: OpenAI API Key Leak Validation
Modify `app/config.py` to say:

```python
DEBUG = True
OPENAI_API_KEY="<insert your_api_key_here>"
```

Save the file. Observe an immediate alert card specifying the OpenAI detector.

### Test Scenario 3: High-Entropy Exception Bypass
Modify `app/config.py` to say:

```python
password="admin123"
```

Save the file. The console will log:
```text
✔ [12:31:11] Clean check: config.py
```
This confirms that low-entropy dummy variable assignments do not trigger security alerts, avoiding false-alarm fatigue.

---

## 📊 HTML Security Dashboard

SecureWatch automatically updates a responsive dark-themed dashboard at `reports/report.html`.

Features of the dashboard:
- Smooth CSS glows and gradients.
- Cards showing stats for **Total Expositions**, **Verified Leaks**, and **Unverified Leaks**.
- Responsive data table containing timestamps, file paths, detector types, status tags, and truncated code snippets.
