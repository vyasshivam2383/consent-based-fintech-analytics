#!/usr/bin/env python
"""
Startup script for Fintech Analytics Platform
Runs both backend and frontend development servers
"""

import subprocess
import sys
import os
import time
import threading

def run_backend():
    """Start FastAPI backend server"""
    print("\n" + "="*60)
    print("Starting FastAPI Backend...")
    print("="*60)
    print("Backend will be available at: http://localhost:8000")
    print("API Docs (Swagger): http://localhost:8000/docs")
    print("="*60 + "\n")
    
    os.chdir(os.path.join(os.path.dirname(__file__), 'api'))
    subprocess.run([sys.executable, 'main.py'])

def run_frontend():
    """Start frontend development server"""
    time.sleep(2)  # Wait for backend to start
    
    print("\n" + "="*60)
    print("Starting Frontend Development Server...")
    print("="*60)
    print("Frontend will be available at: http://localhost:8001")
    print("="*60 + "\n")
    
    os.chdir(os.path.join(os.path.dirname(__file__), 'frontend'))
    subprocess.run([sys.executable, '-m', 'http.server', '8001'])

if __name__ == "__main__":
    print("\n" + "╔" + "="*58 + "╗")
    print("║" + " "*10 + "FINTECH ANALYTICS PLATFORM STARTUP" + " "*14 + "║")
    print("╚" + "="*58 + "╝\n")
    
    # Check if FastAPI is installed
    try:
        import fastapi
    except ImportError:
        print("❌ FastAPI is not installed.")
        print("Install with: pip install -r requirements-api.txt")
        sys.exit(1)
    
    # Create threads for backend and frontend
    backend_thread = threading.Thread(target=run_backend, daemon=False)
    frontend_thread = threading.Thread(target=run_frontend, daemon=False)
    
    print("Starting services...\n")
    
    try:
        backend_thread.start()
        frontend_thread.start()
        
        backend_thread.join()
        frontend_thread.join()
    except KeyboardInterrupt:
        print("\n\n" + "="*60)
        print("Shutting down services...")
        print("="*60)
        sys.exit(0)
