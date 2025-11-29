#!/usr/bin/env python3
"""
Dark AI System - Ngrok Launcher
Quick access to start ngrok tunnel for Dark AI
"""

import subprocess
import sys
import os

def main():
    print("\n" + "="*70)
    print("  🌌 DARK AI SYSTEM - NGROK TUNNEL LAUNCHER")
    print("="*70)
    print("\n🚀 Starting Ngrok tunnel on port 12125...")
    print("\n📋 Make sure Dark AI is running in another terminal!")
    print("   Run: python local_ai.py")
    print("\n" + "="*70)
    print("\n")
    
    try:
        subprocess.run(['ngrok', 'http', '12125'])
    except KeyboardInterrupt:
        print("\n\n🛑 Tunnel stopped")
    except FileNotFoundError:
        print("❌ Ngrok not found")
        sys.exit(1)

if __name__ == '__main__':
    main()
