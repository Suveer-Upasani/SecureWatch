from flask import Flask, jsonify, render_template, send_from_directory
import os
import json

app = Flask(__name__, static_folder='static', template_folder='templates')

# Helper to get findings file path
def get_findings_path():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
    return os.path.join(base_dir, 'reports', 'findings.json')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/findings')
def api_findings():
    path = get_findings_path()
    if os.path.exists(path):
        with open(path) as f:
            data = json.load(f)
    else:
        data = []
    return jsonify(data)

@app.route('/api/status')
def api_status():
    # Simple status endpoint
    return jsonify({"monitor": "active"})

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5010, debug=True)
