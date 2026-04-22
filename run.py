#!/usr/bin/env python3
"""
Threat Intelligence Fusion Platform — Quick Start Runner
Starts both backend API and Streamlit dashboard in one command.
"""
import subprocess
import sys
import os
import time
import threading

ROOT = os.path.dirname(os.path.abspath(__file__))


def run_backend():
    print("🚀 Starting FastAPI backend on http://localhost:8000 ...")
    subprocess.run(
        [sys.executable, "-m", "uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"],
        cwd=ROOT,
    )


def run_dashboard():
    time.sleep(3)  # Wait for backend to boot
    print("🌐 Starting Streamlit dashboard on http://localhost:8501 ...")
    subprocess.run(
        [sys.executable, "-m", "streamlit", "run", "dashboard/app.py",
         "--server.port", "8501",
         "--server.headless", "true",
         "--browser.gatherUsageStats", "false"],
        cwd=ROOT,
    )


if __name__ == "__main__":
    print("""
╔══════════════════════════════════════════════════════════╗
║    🛡️  Threat Intelligence Fusion Platform v1.0          ║
║    SOC-grade IOC enrichment, scoring & visualization     ║
╚══════════════════════════════════════════════════════════╝

    Dashboard →  http://localhost:8501
    API Docs  →  http://localhost:8000/docs
    """)

    backend_thread = threading.Thread(target=run_backend, daemon=True)
    backend_thread.start()

    run_dashboard()
