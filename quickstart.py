#!/usr/bin/env python3
"""
MedSafe AI Quick Start Script
Automates setup and initial configuration
"""

import os
import sys
import subprocess
import argparse

def print_header(text):
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60 + "\n")

def check_python_version():
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8 or higher is required")
        sys.exit(1)
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} detected")

def create_virtual_env():
    if not os.path.exists("venv"):
        print("📦 Creating virtual environment...")
        subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
        print("✅ Virtual environment created")
    else:
        print("✅ Virtual environment already exists")

def install_dependencies():
    print("📥 Installing dependencies...")
    pip_cmd = "venv/Scripts/pip" if os.name == 'nt' else "venv/bin/pip"
    subprocess.run([pip_cmd, "install", "-r", "requirements.txt"], check=True)
    print("✅ Dependencies installed")

def setup_environment():
    if not os.path.exists(".env"):
        print("📝 Creating .env file...")
        with open(".env.example", "r") as f:
            content = f.read()
        with open(".env", "w") as f:
            f.write(content)
        print("✅ .env file created")
    else:
        print("✅ .env file already exists")

def test_installation():
    print("🧪 Testing installation...")
    try:
        import streamlit, pandas, plotly, sklearn
        print("✅ All packages imported successfully")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def start_application():
    print("🚀 Starting MedSafe AI...")
    streamlit_cmd = "venv/Scripts/streamlit" if os.name == 'nt' else "venv/bin/streamlit"
    subprocess.run([streamlit_cmd, "run", "app/main.py"])

def main():
    parser = argparse.ArgumentParser(description='MedSafe AI Quick Start')
    parser.add_argument('--setup', action='store_true', help='Run full setup')
    parser.add_argument('--start', action='store_true', help='Start application')
    parser.add_argument('--test', action='store_true', help='Run tests')
    args = parser.parse_args()

    print_header("🏥 MedSafe AI Quick Start")

    if args.setup:
        check_python_version()
        create_virtual_env()
        install_dependencies()
        setup_environment()
        if test_installation():
            print_header("✅ Setup Complete!")
            print("Run './quickstart.py --start' to launch")
    elif args.start:
        start_application()
    elif args.test:
        pytest_cmd = "venv/Scripts/pytest" if os.name == 'nt' else "venv/bin/pytest"
        subprocess.run([pytest_cmd, "tests/", "-v"])
    else:
        print("Usage: ./quickstart.py --setup | --start | --test")

if __name__ == "__main__":
    main()
