#!/usr/bin/env python3
"""
CareerOS 2.0 — Unified 1-Click Local Runner
===========================================
Boots the full-stack CareerOS Web Studio with a single command or double-click.

What it does:
1. Validates Python (3.9+) and Node.js environment.
2. Auto-installs missing Python dependencies (pip install -r requirements.txt).
3. Initializes `.env` from `.env.example` if missing.
4. Automatically executes SQLite WAL schema migrations.
5. Ensures frontend dependencies are installed (`npm install`).
6. Offers an interactive menu (with 3-second auto-default to Web Studio).
7. Spawns FastAPI backend (port 8000) and Next.js studio (port 3000).
8. Awaits backend readiness and automatically opens the browser.
9. Shuts down all child processes cleanly on Ctrl+C.
"""

import os
import sys
import shutil
import signal
import subprocess
import time
import urllib.request
import webbrowser
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = ROOT_DIR / "frontend"
ENV_FILE = ROOT_DIR / ".env"
ENV_EXAMPLE = ROOT_DIR / ".env.example"
STORAGE_DIR = ROOT_DIR / "storage"

BACKEND_PORT = int(os.getenv("PORT", "8000"))
FRONTEND_PORT = 3000

processes = []


def cleanup(signum=None, frame=None):
    """Terminate all running background processes cleanly."""
    print("\n🛑 Shutting down CareerOS Studio...")
    for proc in processes:
        if proc.poll() is None:
            try:
                if sys.platform == "win32":
                    subprocess.call(["taskkill", "/F", "/T", "/PID", str(proc.pid)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                else:
                    proc.terminate()
            except Exception:
                pass
    print("👋 CareerOS services stopped cleanly.")
    sys.exit(0)


signal.signal(signal.SIGINT, cleanup)
if hasattr(signal, "SIGTERM"):
    signal.signal(signal.SIGTERM, cleanup)


def check_prerequisites():
    """Verify runtime environment and CLI tools."""
    print("=" * 72)
    print("🚀 CAREEROS 2.0 — OPEN-SOURCE AI CAREER COPILOT")
    print("=" * 72)

    # 1. Python version check
    if sys.version_info < (3, 9):
        print(f"❌ Python 3.9+ required. Found Python {sys.version.split()[0]}")
        sys.exit(1)
    print(f"✅ Python Runtime: {sys.version.split()[0]}")

    # 2. Python dependencies check (auto-install for novices)
    try:
        import fastapi
        import uvicorn
        import dotenv
        import pydantic
    except ImportError:
        print("📦 Installing required Python dependencies (one-time setup: pip install -r requirements.txt)...")
        res = subprocess.run([sys.executable, "-m", "pip", "install", "-r", str(ROOT_DIR / "requirements.txt")])
        if res.returncode != 0:
            print("❌ 'pip install -r requirements.txt' failed. Please install dependencies manually.")
            sys.exit(1)
        print("✅ Python dependencies installed.")

    # 3. Node / npm check
    npm_path = shutil.which("npm")
    node_path = shutil.which("node")
    if not npm_path or not node_path:
        print("❌ Node.js and npm are required to run the Next.js frontend studio.")
        print("   Please install Node.js (v18+) from: https://nodejs.org/")
        sys.exit(1)
    print(f"✅ Node.js Runtime detected: {node_path}")

    # 4. .env initialization
    if not ENV_FILE.exists():
        if ENV_EXAMPLE.exists():
            shutil.copy(ENV_EXAMPLE, ENV_FILE)
            print("ℹ️ Initialized .env configuration from .env.example")
        else:
            ENV_FILE.write_text("DEFAULT_MODEL=gemini-3.8-flash\nPORT=8000\n", encoding="utf-8")
            print("ℹ️ Created default .env file")
    else:
        print("✅ Environment configuration loaded (.env)")

    # 5. Storage directory & SQLite migrations
    STORAGE_DIR.mkdir(parents=True, exist_ok=True)
    try:
        sys.path.insert(0, str(ROOT_DIR))
        from engine.storage.migrator import run_migrations
        run_migrations()
        print("✅ SQLite WAL database ready (storage/careeros.db)")
    except Exception as exc:
        print(f"⚠️ Migrations notice: {exc}")

    # 6. Frontend node_modules check
    if not (FRONTEND_DIR / "node_modules").exists():
        print("📦 Installing frontend dependencies (one-time setup)...")
        res = subprocess.run([npm_path, "install"], cwd=str(FRONTEND_DIR), shell=(sys.platform == "win32"))
        if res.returncode != 0:
            print("❌ 'npm install' failed in frontend directory.")
            sys.exit(1)
        print("✅ Frontend dependencies installed.")


def wait_for_backend(url: str, timeout: int = 25) -> bool:
    """Poll backend health check until it responds or times out."""
    start = time.time()
    while time.time() - start < timeout:
        try:
            with urllib.request.urlopen(url, timeout=1.5) as resp:
                if resp.status == 200:
                    return True
        except Exception:
            time.sleep(0.5)
    return False


def get_user_choice(timeout: int = 3) -> str:
    """Prompt user with a 3-second auto-default to Web Studio."""
    print("\n" + "-" * 72)
    print("🎯 CHOOSE AN ACTION (Auto-starting Web Studio in 3 seconds...):")
    print("  [1] 🌐 Launch Web Studio (Next.js + FastAPI + auto-open browser) [DEFAULT]")
    print("  [2] 🔍 Run Instant Terminal ATS Audit on sample resume")
    print("  [3] ⚙️  Inspect active AI Model (.env)")
    print("-" * 72)

    if sys.platform == "win32":
        import msvcrt
        print("Press 1, 2, or 3 (or wait 3s for Web Studio): ", end="", flush=True)
        start_time = time.time()
        while time.time() - start_time < timeout:
            if msvcrt.kbhit():
                char = msvcrt.getch().decode("utf-8", errors="ignore")
                print(char)
                return char.strip()
            time.sleep(0.1)
        print("1 (Auto-started)")
        return "1"
    else:
        import select
        print("Press 1, 2, or 3 (or wait 3s for Web Studio): ", end="", flush=True)
        rlist, _, _ = select.select([sys.stdin], [], [], timeout)
        if rlist:
            char = sys.stdin.readline().strip()
            return char if char else "1"
        print("1 (Auto-started)")
        return "1"


def run_instant_audit():
    """Runs a live ATS audit in terminal for sample candidate."""
    print("\n🔍 Running Forensic ATS Resume Audit in terminal...")
    cmd = [
        sys.executable,
        str(ROOT_DIR / "skills" / "ats-surgeon" / "scripts" / "audit_resume.py"),
        "--resume", str(ROOT_DIR / "resumes" / "sample_resume.md"),
        "--jd", str(ROOT_DIR / "07_TARGET_JDS" / "JD_30_Transformation_Coach_AI_Agile.md"),
        "--format", "table"
    ]
    subprocess.run(cmd)
    print("\n✅ Terminal audit finished. Would you like to launch the Web Studio now? [Y/n]: ", end="", flush=True)
    try:
        ans = input().strip().lower()
        if ans in ("", "y", "yes"):
            launch_studio()
    except (KeyboardInterrupt, EOFError):
        cleanup()


def inspect_env():
    """Display active AI model configuration."""
    print("\n⚙️ Active Model Configuration in .env:")
    if ENV_FILE.exists():
        lines = [l.strip() for l in ENV_FILE.read_text(encoding="utf-8").splitlines() if l.startswith(("DEFAULT_MODEL", "OLLAMA_BASE_URL", "GEMINI_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_API_KEY", "DEEPSEEK_API_KEY", "GROQ_API_KEY"))]
        for l in lines:
            if "KEY=" in l and len(l.split("=", 1)[1]) > 8:
                k, v = l.split("=", 1)
                print(f"  {k}={v[:6]}...{v[-4:]}")
            else:
                print(f"  {l}")
    print("\nLaunching Web Studio now...")
    launch_studio()


def launch_studio():
    """Starts backend and frontend and opens browser."""
    print("\n[1/2] 🐍 Launching FastAPI Backend on http://127.0.0.1:8000 ...")
    backend_cmd = [
        sys.executable,
        str(ROOT_DIR / "careeros_cli.py"),
        "server",
        "--port", str(BACKEND_PORT),
        "--host", "127.0.0.1"
    ]
    backend_proc = subprocess.Popen(
        backend_cmd,
        cwd=str(ROOT_DIR),
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1
    )
    processes.append(backend_proc)

    print("      Waiting for backend readiness...")
    if not wait_for_backend(f"http://127.0.0.1:{BACKEND_PORT}/health", timeout=25):
        print("❌ Backend failed to start. Reviewing backend output:")
        try:
            out, _ = backend_proc.communicate(timeout=2)
            print(out)
        except Exception:
            pass
        cleanup()
        sys.exit(1)
    print("      ✅ Backend is healthy!")

    print(f"\n[2/2] ⚛️  Launching Next.js Studio on http://localhost:{FRONTEND_PORT} ...")
    npm_path = shutil.which("npm")
    frontend_cmd = [npm_path, "run", "dev"]
    frontend_proc = subprocess.Popen(
        frontend_cmd,
        cwd=str(FRONTEND_DIR),
        shell=(sys.platform == "win32")
    )
    processes.append(frontend_proc)

    studio_url = f"http://localhost:{FRONTEND_PORT}"
    print("\n" + "=" * 72)
    print("✨ CAREEROS 2.0 WEB STUDIO IS LIVE")
    print("=" * 72)
    print(f"🌐 Web Studio UI : {studio_url}")
    print(f"🔌 API Endpoints : http://127.0.0.1:{BACKEND_PORT}")
    print(f"📖 Swagger Docs  : http://127.0.0.1:{BACKEND_PORT}/docs")
    print("=" * 72)
    print("Opening studio in your default browser... (Press Ctrl+C to exit)\n")

    time.sleep(1.5)
    try:
        webbrowser.open(studio_url)
    except Exception:
        pass

    # Keep main thread alive monitoring children
    try:
        while True:
            for p in processes:
                if p.poll() is not None:
                    print(f"\n⚠️ Process {p.pid} terminated unexpectedly.")
                    cleanup()
            time.sleep(1)
    except KeyboardInterrupt:
        cleanup()


def main():
    check_prerequisites()
    choice = get_user_choice(timeout=3)
    if choice == "2":
        run_instant_audit()
    elif choice == "3":
        inspect_env()
    else:
        launch_studio()


if __name__ == "__main__":
    main()
