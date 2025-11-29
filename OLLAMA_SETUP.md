# Ollama Setup & Troubleshooting

## Masalah Output Sekarang

```
[WARN] Ollama: NOT CONNECTED
   Run: ollama serve
   Check: curl http://localhost:11434/api/tags
```

Ini terjadi karena **Ollama belum dijalankan** atau **Ollama belum terinstall**.

---

## Solusi

### 1. Install Ollama (jika belum)

**Untuk Windows:**

Download dari: https://ollama.ai/download

Atau gunakan:
```powershell
# Install via winget
winget install Ollama.Ollama

# Or download .msi from https://ollama.ai/download
```

### 2. Start Ollama Service

Buka terminal/PowerShell baru:

```powershell
ollama serve
```

Anda akan melihat output seperti:
```
binding to 0.0.0.0:11434
listening on unix socket /tmp/ollama.sock
```

### 3. Download Models

Buka terminal **baru** lagi (jangan tutup yang sedang running `ollama serve`):

```powershell
# Download your preferred models
ollama pull mistral:latest
ollama pull llama2:13b
ollama pull codellama:latest
ollama pull wizardcoder:latest
ollama pull dolphin:latest

# List downloaded models
ollama list
```

### 4. Verify Connection

Cek apakah Ollama terkoneksi:

```powershell
curl http://localhost:11434/api/tags
```

Jika berhasil, akan melihat JSON dengan list models:
```json
{
  "models": [
    {
      "name": "mistral:latest",
      "modified_at": "...",
      "size": ...
    },
    ...
  ]
}
```

---

## Startup Sequence yang Benar

1. **Terminal 1** - Start Ollama:
   ```powershell
   ollama serve
   # Biarkan berjalan, jangan ditutup
   ```

2. **Terminal 2** - Download models:
   ```powershell
   ollama pull mistral:latest
   ollama pull llama2:13b
   # (download takes time, depends on internet speed)
   ```

3. **Terminal 3** - Start Dark AI server:
   ```powershell
   cd c:\Users\satsiber\Documents\dark_system
   python local_ai.py
   ```

4. **Terminal 4** - Test connection:
   ```powershell
   curl http://localhost:11434/api/tags
   curl http://localhost:12125/health
   ```

---

## Expected Output After Setup

Ketika Ollama **terkoneksi**, startup akan menampilkan:

```
[OK] Ollama: CONNECTED
[MODEL] mistral:latest
[MODELS] Available: 5

[ACCESS] LOCAL:
   Chat:   http://localhost:12125/chat
   Dashboard: http://localhost:12125/dashboard
   Health:    http://localhost:12125/health
   API Status: http://localhost:12125/api/status
```

---

## Troubleshooting

### Error: "ollama: not found" atau "not recognized"

**Solution**: Install Ollama dari https://ollama.ai/download

### Error: "Connection refused"

**Solution**: Start Ollama service
```powershell
ollama serve
```

### Error: "Timeout"

**Solution**: Ollama sedang loading model. Tunggu beberapa saat atau restart.

### Error: "No models available"

**Solution**: Download models terlebih dahulu
```powershell
ollama pull mistral:latest
```

### Port already in use (11434 atau 12125)

**Solution**: 
```powershell
# Find and kill process using port
# For Windows, use Task Manager atau:
netstat -ano | findstr :11434
taskkill /PID <PID> /F
```

### Out of Memory

Jika system freeze saat running:
- Ollama membutuhkan 8GB+ RAM
- Pastikan cukup RAM tersedia
- Jalankan model yang lebih kecil (e.g., mistral:latest, codellama:7b)

---

## Model Recommendations

| Model | Size | RAM Needed | Speed | Quality |
|-------|------|-----------|-------|---------|
| mistral:latest | 4.1GB | 8GB | Fast | Good |
| llama2:13b | 7.4GB | 16GB | Medium | Excellent |
| codellama:latest | 3.7GB | 8GB | Fast | Good (Code) |
| wizardcoder:latest | 3.8GB | 8GB | Fast | Excellent (Code) |
| dolphin:latest | 2.6GB | 8GB | Very Fast | Good |

**Rekomendasi untuk cybersecurity research:**
- Primary: `mistral:latest` (balanced)
- Code Generation: `codellama:latest` atau `wizardcoder:latest`
- Advanced Analysis: `llama2:13b` (if 16GB+ available)

---

## Health Check Endpoints

Setelah Ollama terhubung, test endpoints:

```bash
# Check system health
curl http://localhost:12125/health

# Response (Ollama connected):
{
  "status": "healthy",
  "llm_available": true,
  "llm_model": "mistral:latest",
  "available_models": ["mistral:latest", "llama2:13b", ...],
  "timestamp": "2025-11-16T22:53:46.000000"
}

# Response (Ollama disconnected):
{
  "status": "degraded",
  "llm_available": false,
  "llm_model": "Not connected",
  "available_models": [],
  "timestamp": "..."
}
```

---

## System Requirements

- **RAM**: Minimum 8GB, Recommended 16GB+
- **GPU**: Optional (NVIDIA with CUDA / Apple with Metal)
- **Disk**: Minimum 20GB free
- **Internet**: For downloading models
- **CPU**: Modern Intel/AMD processor

---

## Next Steps

1. ✅ Install Ollama
2. ✅ Run `ollama serve`
3. ✅ Download models
4. ✅ Verify with `curl http://localhost:11434/api/tags`
5. ✅ Run `python local_ai.py`
6. ✅ Access http://localhost:12125/chat
