#!/usr/bin/env python3
"""
Dark AI System - Automatic Ngrok Setup & Installation
Installer untuk setup Ngrok otomatis
"""

import os
import sys
import platform
import subprocess
import shutil
import json
from pathlib import Path
import urllib.request
import zipfile
import stat

def print_header(text):
    """Print formatted header"""
    print("\n" + "="*70)
    print(f"  {text}")
    print("="*70)

def print_success(text):
    """Print success message"""
    print(f"✅ {text}")

def print_error(text):
    """Print error message"""
    print(f"❌ {text}")

def print_info(text):
    """Print info message"""
    print(f"ℹ️  {text}")

def check_internet():
    """Check internet connection"""
    try:
        urllib.request.urlopen('https://www.google.com', timeout=2)
        return True
    except:
        return False

def download_ngrok():
    """Download Ngrok based on OS"""
    print_header("📥 DOWNLOADING NGROK")
    
    # Determine platform
    system = platform.system()
    machine = platform.machine()
    
    if system == "Windows":
        if machine == "AMD64" or machine == "x86_64":
            url = "https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-windows-amd64.zip"
            filename = "ngrok-windows-amd64.zip"
        else:
            url = "https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-windows-386.zip"
            filename = "ngrok-windows-386.zip"
    elif system == "Darwin":  # macOS
        if machine == "arm64":
            url = "https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-darwin-arm64.zip"
        else:
            url = "https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-darwin-amd64.zip"
        filename = "ngrok-macos.zip"
    elif system == "Linux":
        if machine == "aarch64":
            url = "https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-linux-arm64.zip"
        else:
            url = "https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-linux-amd64.zip"
        filename = "ngrok-linux.zip"
    else:
        print_error(f"Unsupported OS: {system}")
        return None
    
    try:
        print_info(f"Downloading: {url}")
        urllib.request.urlretrieve(url, filename)
        print_success(f"Downloaded: {filename}")
        return filename
    except Exception as e:
        print_error(f"Download failed: {e}")
        return None

def extract_ngrok(zip_file, extract_to):
    """Extract Ngrok"""
    print_info(f"Extracting to: {extract_to}")
    
    try:
        with zipfile.ZipFile(zip_file, 'r') as zip_ref:
            zip_ref.extractall(extract_to)
        print_success(f"Extracted: {zip_file}")
        
        # Make executable on Unix
        if platform.system() != "Windows":
            ngrok_path = os.path.join(extract_to, "ngrok")
            os.chmod(ngrok_path, os.stat(ngrok_path).st_mode | stat.S_IEXEC)
        
        return True
    except Exception as e:
        print_error(f"Extraction failed: {e}")
        return False

def add_to_path(ngrok_path):
    """Add Ngrok to system PATH"""
    print_header("🔧 ADDING NGROK TO PATH")
    
    system = platform.system()
    ngrok_dir = os.path.dirname(ngrok_path)
    
    if system == "Windows":
        import subprocess
        try:
            # Add to PATH via registry
            subprocess.run([
                "setx", "PATH",
                f"{ngrok_dir};%PATH%"
            ], check=True)
            print_success("Added to PATH (Windows)")
            print_info("⚠️  Restart PowerShell/CMD untuk apply changes")
            return True
        except Exception as e:
            print_error(f"Failed to add to PATH: {e}")
            return False
    else:
        shell_profile = os.path.expanduser("~/.bashrc")
        if platform.system() == "Darwin":
            shell_profile = os.path.expanduser("~/.zshrc")
        
        try:
            with open(shell_profile, 'a') as f:
                f.write(f"\nexport PATH=\"{ngrok_dir}:$PATH\"\n")
            print_success(f"Added to {shell_profile}")
            return True
        except Exception as e:
            print_error(f"Failed to add to PATH: {e}")
            return False

def verify_ngrok():
    """Verify Ngrok installation"""
    try:
        result = subprocess.run(['ngrok', 'version'], capture_output=True, text=True)
        if result.returncode == 0:
            print_success("Ngrok verified")
            print_info(f"Version: {result.stdout.strip()}")
            return True
    except FileNotFoundError:
        pass
    return False

def setup_ngrok_config():
    """Setup Ngrok configuration"""
    print_header("⚙️  NGROK CONFIGURATION")
    
    config_dir = os.path.expanduser("~/.ngrok2")
    os.makedirs(config_dir, exist_ok=True)
    
    config_file = os.path.join(config_dir, "ngrok.yml")
    
    # Default config
    config = {
        "version": "2",
        "log_level": "info",
        "log_format": "json",
        "console_ui": True,
        "api_key": "ngrok",  # Replace with actual token if provided
    }
    
    try:
        if not os.path.exists(config_file):
            with open(config_file, 'w') as f:
                import yaml
                yaml.dump(config, f)
            print_success(f"Config created: {config_file}")
        else:
            print_info(f"Config already exists: {config_file}")
        return True
    except Exception as e:
        print_error(f"Config setup failed: {e}")
        return False

def create_ngrok_launcher():
    """Create convenient ngrok launcher script"""
    print_header("📝 CREATING NGROK LAUNCHER")
    
    script_content = """#!/usr/bin/env python3
\"\"\"
Dark AI System - Ngrok Launcher
Quick access to start ngrok tunnel for Dark AI
\"\"\"

import subprocess
import sys
import os

def main():
    print("\\n" + "="*70)
    print("  🌌 DARK AI SYSTEM - NGROK TUNNEL LAUNCHER")
    print("="*70)
    print("\\n🚀 Starting Ngrok tunnel on port 5000...")
    print("\\n📋 Make sure Dark AI is running in another terminal!")
    print("   Run: python local_ai.py")
    print("\\n" + "="*70)
    print("\\n")
    
    try:
        subprocess.run(['ngrok', 'http', '5000'])
    except KeyboardInterrupt:
        print("\\n\\n🛑 Tunnel stopped")
    except FileNotFoundError:
        print("❌ Ngrok not found")
        sys.exit(1)

if __name__ == '__main__':
    main()
"""
    
    launcher_path = Path(__file__).parent / "ngrok_tunnel.py"
    
    try:
        with open(launcher_path, 'w') as f:
            f.write(script_content)
        print_success(f"Launcher created: {launcher_path}")
        return str(launcher_path)
    except Exception as e:
        print_error(f"Failed to create launcher: {e}")
        return None

def create_startup_scripts():
    """Create startup scripts for easy launching"""
    print_header("📝 CREATING STARTUP SCRIPTS")
    
    base_dir = Path(__file__).parent
    
    # Windows batch script
    if platform.system() == "Windows":
        batch_content = """@echo off
REM Dark AI System - Complete Startup with Ngrok
title Dark AI System with Ngrok Tunnel
color 02

echo.
echo ===============================================================
echo  DARK AI SYSTEM - AUTO STARTUP WITH NGROK
echo ===============================================================
echo.

REM Check if python is installed
python --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Python not found
    pause
    exit /b 1
)

REM Check if ngrok is installed
ngrok --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo WARNING: Ngrok not found
    echo Run: python ngrok_setup.py
    echo Then try again
    pause
    exit /b 1
)

echo [1/2] Starting Dark AI System...
start "Dark AI" cmd /k python local_ai.py

timeout /t 3 /nobreak

echo [2/2] Starting Ngrok Tunnel...
echo.
echo ===============================================================
echo  NGROK TUNNEL ACTIVE
echo ===============================================================
echo.
echo Copy the "Forwarding" URL and share with others
echo Format: https://[ID].ngrok.io
echo.

ngrok http 5000

pause
"""
        try:
            batch_file = base_dir / "start_dark_ai_ngrok.bat"
            with open(batch_file, 'w') as f:
                f.write(batch_content)
            print_success(f"Batch script created: {batch_file}")
        except Exception as e:
            print_error(f"Failed to create batch script: {e}")
    
    # Shell script for Unix
    if platform.system() in ["Linux", "Darwin"]:
        shell_content = """#!/bin/bash

echo ""
echo "======================================================================="
echo "  DARK AI SYSTEM - AUTO STARTUP WITH NGROK"
echo "======================================================================="
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python3 not found"
    exit 1
fi

# Check Ngrok
if ! command -v ngrok &> /dev/null; then
    echo "WARNING: Ngrok not found"
    echo "Run: python3 ngrok_setup.py"
    exit 1
fi

echo "[1/2] Starting Dark AI System..."
python3 local_ai.py &
DARK_AI_PID=$!

sleep 3

echo "[2/2] Starting Ngrok Tunnel..."
echo ""
echo "======================================================================="
echo "  NGROK TUNNEL ACTIVE"
echo "======================================================================="
echo ""
echo "Copy the 'Forwarding' URL and share with others"
echo ""

ngrok http 5000

# Cleanup
kill $DARK_AI_PID 2>/dev/null
"""
        try:
            shell_file = base_dir / "start_dark_ai_ngrok.sh"
            with open(shell_file, 'w') as f:
                f.write(shell_content)
            os.chmod(shell_file, os.stat(shell_file).st_mode | stat.S_IEXEC)
            print_success(f"Shell script created: {shell_file}")
        except Exception as e:
            print_error(f"Failed to create shell script: {e}")

def main():
    """Main installation process"""
    print_header("🌌 DARK AI SYSTEM - NGROK AUTOMATIC SETUP")
    
    # Check internet
    print_info("Checking internet connection...")
    if not check_internet():
        print_error("No internet connection")
        return False
    print_success("Internet connected")
    
    # Check if already installed
    if verify_ngrok():
        print_info("Ngrok already installed and verified")
        choice = input("\nDo you want to reinstall? (y/n): ").strip().lower()
        if choice != 'y':
            create_startup_scripts()
            print_header("✅ SETUP COMPLETE")
            print_success("Ngrok is ready to use with port 12125!")
            return True
    
    # Download
    zip_file = download_ngrok()
    if not zip_file:
        return False
    
    # Extract
    extract_dir = os.path.expanduser("~/.ngrok")
    os.makedirs(extract_dir, exist_ok=True)
    
    if not extract_ngrok(zip_file, extract_dir):
        return False
    
    # Cleanup zip
    try:
        os.remove(zip_file)
    except:
        pass
    
    # Add to PATH
    ngrok_path = os.path.join(extract_dir, "ngrok.exe" if platform.system() == "Windows" else "ngrok")
    if not add_to_path(extract_dir):
        print_info("Please add to PATH manually or use full path")
    
    # Verify
    if platform.system() == "Windows":
        print_info("Restart PowerShell/CMD and try again")
    else:
        subprocess.run(['source', os.path.expanduser("~/.bashrc")], shell=True)
        if not verify_ngrok():
            print_error("Verification failed after installation")
            return False
    
    # Setup config
    setup_ngrok_config()
    
    # Create launcher
    create_ngrok_launcher()
    
    # Create startup scripts
    create_startup_scripts()
    
    print_header("✅ NGROK SETUP COMPLETE!")
    print_success("Ngrok has been installed and configured")
    print_info("\n📚 Next steps:")
    print_info("1. Restart your terminal")
    print_info("2. Run: python local_ai.py (uses port 12125)")
    print_info("3. Run: python ngrok_tunnel.py (in new terminal)")
    print_info("\nOr use convenience scripts:")
    if platform.system() == "Windows":
        print_info("- Double-click: start_dark_ai_ngrok.bat")
    else:
        print_info("- Run: ./start_dark_ai_ngrok.sh")
    
    return True

if __name__ == '__main__':
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n🛑 Setup cancelled")
        sys.exit(1)
    except Exception as e:
        print_error(f"Unexpected error: {e}")
        sys.exit(1)
