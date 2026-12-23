from flask import Flask, render_template, jsonify
import platform
import psutil
import subprocess

app = Flask(__name__)

def run_git(command):
    try:
        output = subprocess.check_output(command, shell=True, stderr=subprocess.STDOUT, text=True)
        return output.strip()
    except Exception:
        return "Git not initialized yet"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/data')
def get_data():
    system_data = {
        "os": f"{platform.system()} {platform.release()}",
        "machine": platform.machine(),
        "cpu": psutil.cpu_percent(interval=0.5),
        "ram": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage('/').percent
    }
    git_data = {
        "branch": run_git("git branch --show-current") or "No branch yet",
        "status": run_git("git status -s") or "Working tree clean",
        "commits": run_git("git log -n 5 --oneline") or "No commits yet"
    }
    return jsonify({"system": system_data, "git": git_data})

if __name__ == '__main__':
    app.run(debug=True)