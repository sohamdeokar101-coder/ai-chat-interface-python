import subprocess
import time
import sys

def run_app():
    print("🚀 Starting FastAPI Streaming Backend on port 8000...")
    backend = subprocess.Popen([sys.executable, "-m", "uvicorn", "src.api:app", "--port", "8000"])
    
    time.sleep(2)
    
    print("🎨 Launching Streamlit Interactive Chat UI on port 8501...")
    frontend = subprocess.Popen([sys.executable, "-m", "streamlit", "run", "src/ui.py"])

    try:
        backend.wait()
        frontend.wait()
    except KeyboardInterrupt:
        print("\nStopping services...")
        backend.terminate()
        frontend.terminate()

if __name__ == "__main__":
    run_app()