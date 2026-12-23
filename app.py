from flask import Flask, render_template, jsonify, request
import platform
import psutil
import subprocess

app = Flask(__name__)

def run_git(args):
    try:
        output = subprocess.check_output(args, stderr=subprocess.STDOUT, text=True)
        return True, output.strip()
    except subprocess.CalledProcessError as e:
        return False, e.output.strip()
    except Exception as e:
        return False, str(e)

def get_top_processes():
    procs = []
    for p in psutil.process_iter(['pid', 'name', 'memory_percent']):
        try:
            info = p.info
            mem = info['memory_percent'] or 0.0
            procs.append({
                "pid": info['pid'],
                "name": info['name'] or "Unknown",
                "memory": round(mem, 2)
            })
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            continue
    procs.sort(key=lambda x: x['memory'], reverse=True)
    return procs[:5]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/data')
def get_data():
    _, branch = run_git(["git", "branch", "--show-current"])
    _, status = run_git(["git", "status", "-s"])
    _, commits = run_git(["git", "log", "-n", "5", "--oneline"])

    system_data = {
        "os": f"{platform.system()} {platform.release()}",
        "machine": platform.machine(),
        "cpu": psutil.cpu_percent(interval=0.5),
        "ram": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage('/').percent,
        "processes": get_top_processes()
    }
    git_data = {
        "branch": branch or "No branch yet",
        "status": status or "Working tree clean",
        "commits": commits or "No commits yet"
    }
    return jsonify({"system": system_data, "git": git_data})

@app.route('/api/git/commit', methods=['POST'])
def git_commit():
    data = request.get_json()
    message = (data.get("message") or "").strip()
    if not message:
        return jsonify({"success": False, "output": "Please enter a commit message."})

    run_git(["git", "add", "."])
    ok, out = run_git(["git", "commit", "-m", message])
    return jsonify({"success": ok, "output": out or "Committed successfully!"})

@app.route('/api/git/branch', methods=['POST'])
def git_branch():
    data = request.get_json()
    branch_name = (data.get("branch") or "").strip().replace(" ", "-")
    if not branch_name:
        return jsonify({"success": False, "output": "Please enter a branch name."})

    ok, out = run_git(["git", "checkout", "-b", branch_name])
    return jsonify({"success": ok, "output": out or f"Switched to new branch '{branch_name}'"})

if __name__ == '__main__':
    app.run(debug=True)