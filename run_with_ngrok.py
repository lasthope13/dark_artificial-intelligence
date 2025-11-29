#!/usr/bin/env python3
"""
Dark AI System - Run with Ngrok for Remote Access
Automatic tunnel creation for accessing the application from different networks
"""

import subprocess
import time
import os
import sys
import platform
import webbrowser
from pathlib import Path

def check_ngrok_installed():
    """Check if ngrok is installed"""
    try:
        result = subprocess.run(['ngrok', 'version'], capture_output=True, text=True)
        return result.returncode == 0
    except FileNotFoundError:
        return False

def install_ngrok_instructions():
    """Display ngrok installation instructions"""
    print("❌ Ngrok tidak terinstall!")
    print("\n" + "="*70)
    print("📥 LANGKAH INSTALASI NGROK:")
    print("="*70)
    print("\n1. Download ngrok dari: https://ngrok.com/download")
    print("\n2. Extract file ke folder (misal: C:\\ngrok)")
    print("\n3. Buka PowerShell dan jalankan salah satu:")
    print("   • Opsi A (Jika sudah di PATH): ngrok http 5000")
    print("   • Opsi B (Jika belum): C:\\ngrok\\ngrok.exe http 5000")
    print("\n4. Setup auth token (opsional untuk unlimited connections)")
    print("   ngrok config add-authtoken <YOUR_TOKEN>")
    print("   (Dapatkan token di: https://dashboard.ngrok.com/)")
    print("\n" + "="*70)
    sys.exit(1)

def get_ngrok_path():
    """Try to find ngrok executable"""
    common_paths = [
        'ngrok',
        'ngrok.exe',
        'C:\\ngrok\\ngrok.exe',
        os.path.expanduser('~\\ngrok\\ngrok.exe'),
        '/usr/local/bin/ngrok',
        '/opt/ngrok',
    ]
    
    for path in common_paths:
        try:
            result = subprocess.run(
                ['where' if platform.system() == 'Windows' else 'which', path],
                capture_output=True,
                timeout=2
            )
            if result.returncode == 0:
                return path
        except (subprocess.TimeoutExpired, FileNotFoundError):
            continue
    
    return None

def start_ngrok_tunnel():
    """Start ngrok tunnel"""
    print("\n🚀 Memulai Ngrok Tunnel...")
    print("="*70)
    
    ngrok_path = get_ngrok_path()
    if not ngrok_path:
        check_ngrok_installed()
    
    try:
        # Start ngrok
        process = subprocess.Popen(
            [ngrok_path, 'http', '5000', '--log=stdout'],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1
        )
        
        print("✅ Ngrok tunnel dimulai...")
        print("⏳ Menunggu URL publik...")
        time.sleep(3)
        
        return process
        
    except Exception as e:
        print(f"❌ Error memulai ngrok: {e}")
        return None

def start_dark_ai():
    """Start Dark AI application"""
    print("\n🤖 Memulai Dark AI System...")
    print("="*70)
    
    try:
        # Change to the directory
        os.chdir(Path(__file__).parent)
        
        # Start the application
        process = subprocess.Popen(
            [sys.executable, 'local_ai.py'],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1
        )
        
        print("✅ Dark AI System dimulai...")
        return process
        
    except Exception as e:
        print(f"❌ Error memulai Dark AI: {e}")
        return None

def main():
    """Main function"""
    print("\n" + "="*70)
    print("🌌 DARK AI SYSTEM - REMOTE ACCESS SETUP")
    print("="*70)
    
    # Check ngrok
    ngrok_installed = check_ngrok_installed()
    
    if not ngrok_installed:
        print("\n⚠️  Ngrok tidak terinstall")
        print("\n" + "="*70)
        print("📋 PILIHAN:")
        print("="*70)
        print("\n1. Jalankan Dark AI TANPA Ngrok (Hanya akses lokal)")
        print("   - Akses dari: http://localhost:5000")
        print("   - Akses dari jaringan sama: http://192.168.89.11:5000")
        print("\n2. Install Ngrok untuk akses remote")
        print("   - Download: https://ngrok.com/download")
        print("   - Setup: https://ngrok.com/download")
        print("   - Jalankan kembali script ini setelah install")
        print("\n" + "="*70)
        
        choice = input("\nPilih opsi (1/2): ").strip()
        
        if choice == '2':
            install_ngrok_instructions()
        elif choice != '1':
            print("❌ Input tidak valid")
            sys.exit(1)
        
        print("\n✅ Melanjutkan tanpa Ngrok...")
        start_dark_ai_only()
    else:
        print("\n✅ Ngrok terdeteksi!")
        print("Mode: Ngrok Tunnel (Akses dari jaringan berbeda)")
        start_with_ngrok()

def start_dark_ai_only():
    """Start only Dark AI without Ngrok"""
    print("\n📋 PROSES STARTUP:")
    print("-" * 70)
    print("\n🤖 Memulai Dark AI System...")
    
    try:
        os.chdir(Path(__file__).parent)
        
        print("\n" + "="*70)
        print("✅ DARK AI SYSTEM STARTED!")
        print("="*70)
        print("\n📱 AKSES LOKAL:")
        print("   • Chat:      http://localhost:5000/chat")
        print("   • Dashboard: http://localhost:5000/dashboard")
        print("\n🌍 AKSES JARINGAN LOKAL (dari komputer lain):")
        print("   • Chat:      http://192.168.89.11:5000/chat")
        print("   • Dashboard: http://192.168.89.11:5000/dashboard")
        print("\n💡 UNTUK AKSES REMOTE (dari jaringan berbeda):")
        print("   • Install Ngrok: https://ngrok.com/download")
        print("   • Jalankan: run_with_ngrok.py")
        print("\n" + "="*70)
        print("⏳ Aplikasi berjalan di port 12125... Tekan Ctrl+C untuk stop")
        print("="*70 + "\n")
        
        subprocess.run([sys.executable, 'local_ai.py'])
        
    except KeyboardInterrupt:
        print("\n\n🛑 Sistem dihentikan")
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

def start_with_ngrok():
    """Start with Ngrok tunnel"""
    print("\nMode: Ngrok Tunnel (Akses dari jaringan berbeda)")
    
    print("\n📋 PROSES STARTUP:")
    print("-" * 70)
    
    # Start Dark AI
    print("\n[1/2] Memulai Dark AI System...")
    ai_process = start_dark_ai()
    if not ai_process:
        print("❌ Gagal memulai Dark AI")
        sys.exit(1)
    
    time.sleep(2)
    
    # Start Ngrok
    print("\n[2/2] Memulai Ngrok Tunnel...")
    ngrok_process = start_ngrok_tunnel()
    if not ngrok_process:
        print("❌ Gagal memulai Ngrok")
        sys.exit(1)
    
    # Display info
    print("\n" + "="*70)
    print("✅ SISTEM SIAP!")
    print("="*70)
    print("\n📱 AKSES LOKAL:")
    print("   • Chat:      http://localhost:5000/chat")
    print("   • Dashboard: http://localhost:5000/dashboard")
    print("\n🌍 AKSES JARINGAN LOKAL:")
    print("   • Chat:      http://192.168.89.11:5000/chat")
    print("   • Dashboard: http://192.168.89.11:5000/dashboard")
    print("\n🌐 AKSES REMOTE (Ngrok):")
    print("   • Buka terminal Ngrok terpisah untuk melihat URL publik")
    print("   • Format: https://[NGROK_ID].ngrok.io/chat")
    print("\n" + "="*70)
    print("⏳ Aplikasi berjalan... Tekan Ctrl+C untuk stop")
    print("="*70 + "\n")
    
    # Keep running
    try:
        ai_process.wait()
    except KeyboardInterrupt:
        print("\n\n🛑 Menghentikan sistem...")
        ai_process.terminate()
        if ngrok_process:
            ngrok_process.terminate()
        print("✅ Sistem dihentikan")

if __name__ == '__main__':
    main()
