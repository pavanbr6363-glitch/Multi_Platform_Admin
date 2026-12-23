# Multi-Platform System Administration & Project Version Control

A web-based dashboard built with **Python (Flask)**, **psutil**, and **Git** to monitor live system resources and manage project version control from a single interface.

## Features
- **Live System Monitoring:** Displays OS, architecture, CPU, RAM, and Disk usage (auto-refreshes every 3 seconds).
- **Top 5 Running Processes:** Tracks active processes consuming the most RAM.
- **Git Status Viewer:** Shows the current branch, modified files status, and recent 5 commits.
- **Quick Git Actions:** Stage and commit changes or create and switch to a new branch directly from the browser.

## Tech Stack
- Python, Flask, `psutil`, `platform`, `subprocess`
- HTML, CSS, JavaScript
- Git & GitHub

## How to Run Locally
```bash
git clone https://github.com/pavanbr6363-glitch/Multi_Platform_Admin.git
cd Multi_Platform_Admin
pip install flask psutil
python app.py
```

Then open `[http://127.0.0.1:5000](http://127.0.0.1:5000)` in your browser.
