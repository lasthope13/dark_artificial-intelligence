# 🌌 Dark AI System - Panduan Akses Remote

## Cara Mengakses dari Jaringan Berbeda

### **Opsi 1: Ngrok (REKOMENDASI - Paling Mudah & Aman) ⭐**

#### Instalasi Ngrok:
1. Download dari: https://ngrok.com/download
2. Extract ke folder (misal: `C:\ngrok`)
3. (Opsional) Add ke PATH atau setup auth token

#### Menjalankan dengan Ngrok:

**Cara A - Menggunakan Script (Otomatis):**
```powershell
python run_with_ngrok.py
```

**Cara B - Menggunakan Batch File (Windows):**
```cmd
run_with_ngrok.bat
```

**Cara C - Manual (Dua Terminal Terpisah):**

Terminal 1 - Jalankan Dark AI:
```powershell
python local_ai.py
```

Terminal 2 - Jalankan Ngrok:
```powershell
ngrok http 12125
```

#### Output Ngrok:
```
Forwarding                    https://abc123-456.ngrok.io -> http://localhost:5000
```

Akses aplikasi dari mana saja:
- **Chat**: https://abc123-456.ngrok.io/chat
- **Dashboard**: https://abc123-456.ngrok.io/dashboard

---

### **Opsi 2: Port Forwarding Router**

1. Akses router settings: 192.168.1.1 atau 192.168.0.1
2. Login dengan credential router
3. Cari menu "Port Forwarding" atau "Virtual Server"
4. Setup:
   - External Port: 5000
   - Internal IP: 192.168.89.11
   - Internal Port: 5000
5. Cari public IP Anda: https://whatismyipaddress.com
6. Akses: http://[PUBLIC_IP]:5000/chat

**Kekurangan:**
- ⚠️ Perlu akses router
- ⚠️ Rawan keamanan jika tidak dikonfigurasi dengan benar
- ⚠️ IP publik bisa berubah

---

### **Opsi 3: Cloudflare Tunnel (Professional)**

```powershell
# Install cloudflared
# https://developers.cloudflare.com/cloudflare-one/connections/connect-applications/

cloudflared tunnel login
cloudflared tunnel create dark-ai
cloudflared tunnel route dns dark-ai yourdomain.com
cloudflared tunnel run dark-ai --url http://localhost:5000
```

**Keuntungan:**
- ✅ Gratis untuk domain sendiri
- ✅ Managed tunnel
- ✅ Automatic SSL
- ✅ DDoS protection

---

### **Opsi 4: SSH Tunneling (Jika Ada Server)**

```powershell
ssh -R 5000:localhost:5000 user@remote-server.com
```

---

## 📊 Perbandingan Opsi

| Opsi | Setup | Keamanan | Gratis | Kemudahan | Rekomendassi |
|------|-------|----------|--------|-----------|--------------|
| Ngrok | Mudah | Tinggi | Ya | ⭐⭐⭐⭐⭐ | **Terbaik** |
| Port Forwarding | Sedang | Rendah | Ya | ⭐⭐⭐ | Rumit |
| Cloudflare | Sedang | Tinggi | Ya | ⭐⭐⭐⭐ | Professional |
| SSH Tunnel | Sulit | Tinggi | Tergantung | ⭐⭐⭐ | Teknis |

---

## 🔐 Tips Keamanan

1. **Gunakan HTTPS** (Ngrok & Cloudflare sudah support)
2. **Setup Authentication** jika akses publik
3. **Jangan share URL dengan orang tidak terpercaya**
4. **Monitor akses** dari different locations
5. **Batasi koneksi** jika perlu

---

## 📱 Akses dari Berbagai Perangkat

Setelah setup Ngrok atau Port Forwarding:

- **Dari PC Lain**: Buka browser → URL
- **Dari Mobile**: Buka URL di mobile browser
- **Dari API**: Gunakan URL dalam requests
- **Dari CLI**: `curl https://[URL]:5000/api/status`

---

## 🆘 Troubleshooting

### "Ngrok command not found"
```powershell
# Solution: Add ngrok to PATH atau gunakan full path
C:\ngrok\ngrok.exe http 5000
```

### "Connection refused"
- Pastikan Dark AI sudah running (`python local_ai.py`)
- Check port 5000 tidak terpakai
- Check firewall settings

### "Ngrok URL tidak stabil"
- Upgrade ke ngrok Pro untuk persistent URL
- Atau setup Cloudflare Tunnel

### "Akses lambat dari remote"
- Normal untuk jaringan internet
- Gunakan Ngrok Pro untuk prioritas bandwidth

---

## 📚 Resources

- **Ngrok**: https://ngrok.com
- **Cloudflare Tunnel**: https://developers.cloudflare.com/cloudflare-one/
- **Dynamic DNS**: https://www.dyndns.com/
- **Let's Encrypt**: https://letsencrypt.org/

---

## ✅ Checklist Setup Remote Access

- [ ] Download & Install Ngrok (recommended)
- [ ] Test local access: http://localhost:5000/chat
- [ ] Start ngrok tunnel
- [ ] Get public URL
- [ ] Test dari perangkat lain
- [ ] Share URL dengan yang membutuhkan

---

**Created by: lasthope13** 🌌
