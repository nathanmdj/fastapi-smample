#!/usr/bin/env python3
"""
FastAPI Template Startup Script
================================

This script helps you get started quickly with the FastAPI template.
It checks dependencies and provides helpful instructions.
"""

import sys
import subprocess
import importlib.util

def check_package(package_name):
    """Check if a package is installed"""
    spec = importlib.util.find_spec(package_name)
    return spec is not None

def install_requirements():
    """Install requirements from requirements.txt"""
    print("📦 Installing requirements...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Requirements installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install requirements: {e}")
        return False

def start_server():
    """Start the FastAPI development server"""
    print("🚀 Starting FastAPI development server...")
    print("📖 Access documentation at: http://localhost:8000/docs")
    print("🌐 API available at: http://localhost:8000")
    print("⏹️  Press Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        subprocess.run([sys.executable, "-m", "uvicorn", "main:app", "--reload", "--host", "0.0.0.0", "--port", "8000"])
    except KeyboardInterrupt:
        print("\n✋ Server stopped by user")
    except FileNotFoundError:
        print("❌ uvicorn not found. Please install requirements first.")
    except Exception as e:
        print(f"❌ Error starting server: {e}")

def main():
    print("🎓 FastAPI Educational Template")
    print("=" * 30)
    
    # Check if FastAPI is installed
    if not check_package("fastapi"):
        print("📦 FastAPI not found. Installing requirements...")
        if not install_requirements():
            print("❌ Installation failed. Please install manually:")
            print("   pip install -r requirements.txt")
            sys.exit(1)
    else:
        print("✅ FastAPI is already installed")
    
    # Check if uvicorn is installed
    if not check_package("uvicorn"):
        print("📦 uvicorn not found. Installing requirements...")
        if not install_requirements():
            print("❌ Installation failed. Please install manually:")
            print("   pip install -r requirements.txt")
            sys.exit(1)
    
    print("✅ All dependencies are ready!")
    print()
    
    # Start the server
    start_server()

if __name__ == "__main__":
    main()