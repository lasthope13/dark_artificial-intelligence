# 🚀 Dark AI System - Ngrok Quick Setup

## ⚡ 30-Second Quick Start

### **Windows:**
```powershell
# Run setup
python ngrok_setup.py

# Restart PowerShell

# Double-click this file (atau run):
start_dark_ai_ngrok.bat
```

### **Mac/Linux:**
```bash
# Run setup
python3 ngrok_setup.py

# Run convenience script:
./start_dark_ai_ngrok.sh
```

---

## 📋 What the Setup Does

✅ Downloads Ngrok automatically  
✅ Installs to `~/.ngrok`  
✅ Adds to system PATH  
✅ Creates convenient launcher scripts  
✅ Sets up configuration  

---

## 🎯 Step-by-Step

### **Step 1: Run Setup (One-time)**
```powershell
python ngrok_setup.py
```

Output:
```
======================================================================
  DARK AI SYSTEM - NGROK AUTOMATIC SETUP
======================================================================

✅ Internet connected
✅ Downloading Ngrok...
✅ Downloaded: ngrok-windows-amd64.zip
✅ Extracted...
✅ Added to PATH...
✅ NGROK SETUP COMPLETE!
```

### **Step 2: Restart Terminal**
Close and reopen PowerShell/CMD

### **Step 3: Verify Installation**
```powershell
ngrok --version
```

Should show version number

### **Step 4: Run Dark AI + Ngrok**

**Option A - Convenience Script (Easiest):**
```powershell
# Windows
start_dark_ai_ngrok.bat

# Mac/Linux
./start_dark_ai_ngrok.sh
```

**Option B - Manual (Two terminals):**

Terminal 1:
```powershell
python local_ai.py
```

Terminal 2:
```powershell
python ngrok_tunnel.py
```

### **Step 5: Share URL**

Ngrok output:
```
Forwarding                    https://abc123-456.ngrok.io -> http://localhost:12125
```

Share: `https://abc123-456.ngrok.io/chat`

---

## 📁 Created Files

- `ngrok_setup.py` - Automatic installer
- `ngrok_tunnel.py` - Quick ngrok launcher
- `start_dark_ai_ngrok.bat` - Windows convenience script
- `start_dark_ai_ngrok.sh` - Mac/Linux convenience script

---

## 🔧 Troubleshooting

### "ngrok: command not found"
```powershell
# Solution 1: Restart terminal
# Solution 2: Full path
& "$env:USERPROFILE\.ngrok\ngrok" http 5000
# Solution 3: Re-run setup
python ngrok_setup.py
```

### "Connection refused"
- Make sure Dark AI is running
- Check: `http://localhost:5000/chat` first

### "Ngrok dashboard error"
- Normal - tunnel is still working
- Check forwarding URL in console

---

## 📊 After Setup

**You now have:**
- ✅ Dark AI running locally
- ✅ Ngrok tunnel to internet
- ✅ Public URL anyone can access
- ✅ No GitHub login required for users

**Share this with others:**
```
🌌 Dark AI System
📌 Access here: https://abc123.ngrok.io/chat
⚡ Works in any browser
🔒 Secure encrypted tunnel
```

---

## 💡 Tips

1. **URL changes each restart** (unless Ngrok Pro)
2. **Session timeout after 2 hours** (free plan) - just restart
3. **Bandwidth limit**: ~20 GB/month (free)
4. **Need persistent URL?** → Upgrade Ngrok Pro

---

## ✨ Pro Tips

**Upgrade to Ngrok Pro for:**
- Persistent URLs
- Unlimited bandwidth
- Reserved domains
- Custom domain routing

Visit: https://ngrok.com/pricing

---

## 🎉 You're Done!

Dark AI System is now accessible from anywhere!

**Questions?** Check REMOTE_ACCESS_GUIDE.md or MULTIPLE_USERS_ACCESS.md

---

*Created by: lasthope13* 🌌
