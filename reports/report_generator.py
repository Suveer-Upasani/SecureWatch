import json
import os
from datetime import datetime
from config.settings import REPORTS_FILE, BASE_DIR

class ReportGenerator:
    @staticmethod
    def append_finding(finding: dict):
        """Appends a detected vulnerability event securely into findings.json and updates the HTML report."""
        # Ensure directories exist
        os.makedirs(os.path.dirname(REPORTS_FILE), exist_ok=True)
        
        current_data = []
        if os.path.exists(REPORTS_FILE) and os.path.getsize(REPORTS_FILE) > 0:
            try:
                with open(REPORTS_FILE, "r") as f:
                    current_data = json.load(f)
            except json.JSONDecodeError:
                current_data = []

        # Enrich leak structural payload
        payload = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "file": finding["file"],
            "detector": finding["detector"],
            "verified": finding["verified"],
            "snippet_preview": finding["raw_line"][:50]
        }
        
        current_data.append(payload)
        
        with open(REPORTS_FILE, "w") as f:
            json.dump(current_data, f, indent=2)
            
        # Update HTML dashboard
        ReportGenerator.generate_html_report(current_data)

    @staticmethod
    def generate_html_report(findings: list):
        """Generates a premium dark-themed HTML report representing the findings."""
        html_file = os.path.join(BASE_DIR, "reports", "report.html")
        
        total_leaks = len(findings)
        verified_leaks = sum(1 for f in findings if f.get("verified", False))
        unverified_leaks = total_leaks - verified_leaks
        
        table_rows = ""
        if not findings:
            table_rows = """
            <tr>
                <td colspan="5" class="empty-state">
                    <div class="empty-icon">🛡️</div>
                    <p>No active leaks detected. Your codebase is clean!</p>
                </td>
            </tr>
            """
        else:
            for item in reversed(findings):
                status_class = "verified" if item.get("verified", False) else "unverified"
                dot_color = "red" if item.get("verified", False) else "yellow"
                status_text = "Verified Leak" if item.get("verified", False) else "Unverified Leak"
                snippet = item.get("snippet_preview", "")
                
                table_rows += f"""
                <tr>
                    <td class="timestamp">{item['timestamp']}</td>
                    <td class="file-path">{item['file']}</td>
                    <td><span class="detector-tag">{item['detector']}</span></td>
                    <td>
                        <span class="status-badge {status_class}">
                            <span class="dot {dot_color}"></span>{status_text}
                        </span>
                    </td>
                    <td><div class="snippet" title="{snippet}">{snippet}</div></td>
                </tr>
                """

        html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SecureWatch Security Dashboard</title>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&family=JetBrains+Mono:wght@400;700&display=swap" rel="stylesheet">
    <style>
        :root {{
            --bg-dark: #0b0f19;
            --bg-card: rgba(17, 24, 39, 0.7);
            --border: rgba(255, 255, 255, 0.08);
            --text-primary: #f3f4f6;
            --text-secondary: #9ca3af;
            --primary: #ef4444;
            --primary-glow: rgba(239, 68, 68, 0.15);
            --success: #10b981;
            --accent: #8b5cf6;
        }}
        
        * {{
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }}
        
        body {{
            background-color: var(--bg-dark);
            color: var(--text-primary);
            font-family: 'Outfit', sans-serif;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            overflow-x: hidden;
            position: relative;
        }}

        body::before {{
            content: '';
            position: absolute;
            top: -10%;
            left: -10%;
            width: 50%;
            height: 50%;
            background: radial-gradient(circle, rgba(239, 68, 68, 0.08) 0%, transparent 70%);
            z-index: 0;
            pointer-events: none;
        }}

        body::after {{
            content: '';
            position: absolute;
            bottom: -10%;
            right: -10%;
            width: 50%;
            height: 50%;
            background: radial-gradient(circle, rgba(139, 92, 246, 0.08) 0%, transparent 70%);
            z-index: 0;
            pointer-events: none;
        }}
        
        .container {{
            width: 100%;
            max-width: 1200px;
            margin: 0 auto;
            padding: 2.5rem 1.5rem;
            z-index: 1;
            position: relative;
        }}
        
        header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 3rem;
            border-bottom: 1px solid var(--border);
            padding-bottom: 1.5rem;
        }}
        
        .logo-container {{
            display: flex;
            align-items: center;
            gap: 0.75rem;
        }}

        .logo-shield {{
            font-size: 2rem;
            animation: pulse 2s infinite alternate;
        }}

        @keyframes pulse {{
            0% {{ transform: scale(1); filter: drop-shadow(0 0 2px var(--primary)); }}
            100% {{ transform: scale(1.05); filter: drop-shadow(0 0 10px var(--primary)); }}
        }}
        
        h1 {{
            font-size: 2.25rem;
            font-weight: 800;
            letter-spacing: -0.025em;
            background: linear-gradient(135deg, #fff 0%, var(--text-secondary) 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}
        
        .badge {{
            background-color: var(--primary-glow);
            color: var(--primary);
            border: 1px solid rgba(239, 68, 68, 0.3);
            padding: 0.25rem 0.75rem;
            border-radius: 9999px;
            font-size: 0.85rem;
            font-weight: 600;
            letter-spacing: 0.05em;
            text-transform: uppercase;
        }}
        
        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
            gap: 1.5rem;
            margin-bottom: 2.5rem;
        }}
        
        .card {{
            background: var(--bg-card);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid var(--border);
            border-radius: 1rem;
            padding: 1.5rem;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            position: relative;
            overflow: hidden;
        }}

        .card::before {{
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 2px;
            background: linear-gradient(90deg, transparent, var(--border), transparent);
            transition: all 0.5s;
        }}

        .card:hover {{
            transform: translateY(-4px);
            border-color: rgba(255, 255, 255, 0.15);
            box-shadow: 0 10px 30px -10px rgba(0, 0, 0, 0.5);
        }}

        .card:hover::before {{
            background: linear-gradient(90deg, transparent, var(--accent), transparent);
        }}
        
        .stat-label {{
            font-size: 0.875rem;
            color: var(--text-secondary);
            margin-bottom: 0.5rem;
        }}
        
        .stat-value {{
            font-size: 2.5rem;
            font-weight: 800;
            color: #fff;
            line-height: 1.2;
        }}
        
        .table-container {{
            background: var(--bg-card);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid var(--border);
            border-radius: 1rem;
            overflow: hidden;
            margin-bottom: 2rem;
        }}
        
        table {{
            width: 100%;
            border-collapse: collapse;
            text-align: left;
        }}
        
        th {{
            background: rgba(255, 255, 255, 0.02);
            padding: 1rem 1.5rem;
            font-size: 0.85rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: var(--text-secondary);
            border-bottom: 1px solid var(--border);
        }}
        
        td {{
            padding: 1.25rem 1.5rem;
            border-bottom: 1px solid var(--border);
            font-size: 0.95rem;
            vertical-align: middle;
        }}
        
        tr:last-child td {{
            border-bottom: none;
        }}
        
        tr {{
            transition: background-color 0.2s;
        }}
        
        tr:hover {{
            background-color: rgba(255, 255, 255, 0.02);
        }}
        
        .timestamp {{
            font-family: 'JetBrains Mono', monospace;
            color: var(--text-secondary);
            font-size: 0.85rem;
        }}
        
        .file-path {{
            font-family: 'JetBrains Mono', monospace;
            font-weight: 600;
            color: #fff;
        }}
        
        .detector-tag {{
            display: inline-flex;
            align-items: center;
            background: rgba(139, 92, 246, 0.1);
            color: #a78bfa;
            border: 1px solid rgba(139, 92, 246, 0.2);
            padding: 0.25rem 0.6rem;
            border-radius: 6px;
            font-size: 0.8rem;
            font-weight: 600;
            font-family: 'JetBrains Mono', monospace;
        }}
        
        .status-badge {{
            display: inline-flex;
            align-items: center;
            gap: 0.35rem;
            font-size: 0.8rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.03em;
        }}
        
        .status-badge.verified {{
            color: var(--primary);
        }}
        
        .status-badge.unverified {{
            color: #fbbf24;
        }}
        
        .dot {{
            width: 6px;
            height: 6px;
            border-radius: 50%;
        }}

        .dot.red {{ background-color: var(--primary); box-shadow: 0 0 8px var(--primary); }}
        .dot.yellow {{ background-color: #fbbf24; box-shadow: 0 0 8px #fbbf24; }}
        
        .snippet {{
            font-family: 'JetBrains Mono', monospace;
            background: rgba(0, 0, 0, 0.3);
            padding: 0.35rem 0.6rem;
            border-radius: 6px;
            font-size: 0.85rem;
            color: #f43f5e;
            border: 1px solid rgba(244, 63, 94, 0.1);
            max-width: 300px;
            overflow: hidden;
            text-overflow: ellipsis;
            white-space: nowrap;
        }}
        
        .empty-state {{
            padding: 4rem 2rem;
            text-align: center;
            color: var(--text-secondary);
        }}

        .empty-icon {{
            font-size: 3rem;
            margin-bottom: 1rem;
            color: var(--success);
            filter: drop-shadow(0 0 8px rgba(16, 185, 129, 0.2));
        }}

        .footer {{
            margin-top: auto;
            text-align: center;
            padding: 2rem 0;
            color: var(--text-secondary);
            font-size: 0.85rem;
            border-top: 1px solid var(--border);
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <div class="logo-container">
                <span class="logo-shield">🛡️</span>
                <h1>SecureWatch Findings</h1>
            </div>
            <span class="badge">Live Monitoring Active</span>
        </header>
        
        <div class="stats-grid">
            <div class="card">
                <div class="stat-label">Total Expositions</div>
                <div class="stat-value" style="color: #fff;">{total_leaks}</div>
            </div>
            <div class="card">
                <div class="stat-label">Verified Leaks</div>
                <div class="stat-value" style="color: var(--primary);">{verified_leaks}</div>
            </div>
            <div class="card">
                <div class="stat-label">Unverified Leaks</div>
                <div class="stat-value" style="color: #fbbf24;">{unverified_leaks}</div>
            </div>
        </div>
        
        <div class="table-container">
            <table>
                <thead>
                    <tr>
                        <th style="width: 20%;">Detected At</th>
                        <th style="width: 25%;">File Path</th>
                        <th style="width: 15%;">Detector Type</th>
                        <th style="width: 15%;">Verification</th>
                        <th style="width: 25%;">Snippet Preview</th>
                    </tr>
                </thead>
                <tbody>
                    {table_rows}
                </tbody>
            </table>
        </div>
        
        <div class="footer">
            <p>SecureWatch Real-Time Secret Monitoring Dashboard — Generated on {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>
        </div>
    </div>
</body>
</html>
"""
        with open(html_file, "w") as f:
            f.write(html_content)
