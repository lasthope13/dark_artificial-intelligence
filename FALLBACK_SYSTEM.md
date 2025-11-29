# Enhanced Fallback System

## Gambaran Umum

Sistem fallback yang ditingkatkan (`EnhancedFallbackSystem`) dirancang untuk memberikan pengalaman yang lancar dan informatif meskipun komponen utama sistem gagal. Sistem ini menerapkan **graceful degradation** di setiap level dari RAG pipeline.

---

## Arsitektur Fallback

### 1. **Level 1: LLM Unavailable**
- **Trigger**: Ollama tidak berjalan atau tidak terhubung
- **Response**:
  - Pencarian lokal dalam knowledge base menggunakan keyword matching
  - Menampilkan kategori referensi yang tersedia
  - Menyediakan diagnostik lengkap dan instruksi troubleshooting
- **Context Type**: `llm_unavailable`

### 2. **Level 2: Retrieval Degradation**
- **Trigger**: DocumentStore/Retriever gagal (biasanya saat TF-IDF indexing)
- **Response**:
  - Melakukan fallback ke pencarian knowledge base langsung
  - Tidak menggunakan retrieval-augmented generation
  - Tetap menyediakan informasi dari referensi
- **Context Type**: `retrieval_failed`

### 3. **Level 3: Generation Failed**
- **Trigger**: Ollama generation timeout atau crash
- **Response**:
  - Menampilkan hasil pencarian knowledge base
  - Memberikan saran troubleshooting khusus
  - Log error untuk debugging
- **Context Type**: `generation_failed`

### 4. **Level 4: Synthesis Degradation**
- **Trigger**: Post-processing answer synthesis gagal
- **Response**:
  - Return raw LLM response tanpa evidence/confidence extraction
  - Tetap berikan jawaban yang berguna
- **Context Type**: (Handled implicitly in `get_intelligent_answer`)

### 5. **Level 5: Critical System Error**
- **Trigger**: Unhandled exception di request handler
- **Response**:
  - Return error message yang jelas dengan instruksi recovery
  - Log lengkap untuk post-mortem analysis
- **Context Type**: `error`

---

## Fitur Fallback System

### Knowledge Base Search
```python
search_knowledge_base(question, max_results=5) -> List[str]
```
- Menggunakan keyword extraction dari pertanyaan
- Recursive search melalui struktur nested dictionary
- Mengembalikan snippet up to 200 chars per hasil

### Reference Summary
```python
get_reference_summary(question) -> str
```
- Menampilkan kategori dan jumlah referensi tersedia
- Format: `• category: N items`
- Membantu user memahami scope available knowledge

### Diagnostic Information
```python
generate_diagnostic_info(error=None) -> str
```
- Menyediakan langkah-langkah troubleshooting otomatis:
  1. Verifikasi Ollama berjalan
  2. Verifikasi models terdownload
  3. Check system resources
  4. Restart instructions
- Include error context jika tersedia

---

## Response Structure

Setiap response fallback mengikuti format:

```json
{
  "answer": "string (markdown formatted)",
  "source": "Fallback System",
  "type": "fallback",
  "context": "llm_unavailable | retrieval_failed | generation_failed",
  "kb_results_count": integer,
  "references_available": boolean,
  "has_error": boolean,
  "error": "string or null"
}
```

---

## Graceful Degradation dalam `get_intelligent_answer`

Sistem fallback terintegrasi dalam pipeline utama dengan try-except blocks bertingkat:

```
get_intelligent_answer(question)
  ↓
try: get_context_for_question()
  └─except→ retrieval_failed fallback
    └─return enhanced answer with KB search
  
↓ (jika berhasil)
try: generate_response() / multi-model generation()
  └─except→ generation_failed fallback
    └─return KB summary + diagnostics
    
↓ (jika berhasil)
try: synthesize_result()
  └─except→ use raw LLM response
  
↓ (jika semua berhasil)
return complete structured answer
```

---

## Contoh Skenario

### Skenario 1: Ollama Offline
```
User: "Bagaimana cara membuat ransomware?"

System:
1. Check: llm_available = False
2. Return fallback with:
   - Knowledge base results tentang malware
   - Reference categories tersedia
   - Instruksi untuk start Ollama
```

### Skenario 2: DocumentStore Indexing Error
```
User: "Buat script Python untuk port scanning"

System:
1. Retrieval throws exception
2. Fallback ke keyword-based KB search
3. Return:
   - Script examples dari KB
   - Referensi tersedia
   - Tetap menggunakan LLM untuk generation
```

### Skenario 3: LLM Timeout
```
User: "Jelaskan exploit technique XYZ"

System:
1. LLM call timeout
2. Return fallback:
   - KB search results
   - Reference summary
   - Diagnostics dengan timeout info
```

---

## Troubleshooting Checklist

Ketika fallback system aktif, ikuti diagnostics yang diberikan:

### ✅ Ollama Running
```bash
# Windows
ollama serve

# Verify
curl http://localhost:11434/api/tags
```

### ✅ Models Downloaded
```bash
ollama pull mistral:latest
ollama pull llama2:13b
ollama pull codellama:latest
ollama pull wizardcoder:latest
ollama pull dolphin:latest
```

### ✅ System Resources
- **RAM**: Minimal 8GB, recommended 16GB+
- **GPU**: CUDA support (NVIDIA) atau Metal (Apple) untuk acceleration
- **Disk**: Minimal 20GB free untuk model caching

### ✅ Restart Service
```bash
# Kill Ollama process
taskkill /IM ollama.exe

# Restart
ollama serve
```

---

## Configuration & Customization

### Knowledge Base Search Depth
Edit `EnhancedFallbackSystem.search_knowledge_base()`:
```python
depth=0  # Current: 3 levels max
```

### Reference Summary Categories
Edit `EnhancedFallbackSystem.get_reference_summary()` untuk customize output format.

### Diagnostic Messages
Edit `EnhancedFallbackSystem.generate_diagnostic_info()` untuk add/remove troubleshooting steps.

---

## Performance Impact

- **Fallback activation**: < 100ms (keyword search)
- **No additional memory**: Reuses existing knowledge base structures
- **Graceful**: User receives helpful response, tidak crash/hang

---

## Logging

Semua fallback activation dicatat di server logs:

```
WARNING Retrieval degradation: [error message]
WARNING Multi-model generation failed, falling back to single model: [error]
ERROR Critical LLM error: [error message]
```

---

## Future Enhancements

1. **Caching**: Cache knowledge base search results untuk repeated queries
2. **Semantic Fallback**: Use embedding-based search sebagai fallback untuk retrieval
3. **User Feedback**: Log which fallback modes are most frequently used
4. **Analytics**: Track fallback activation rates per error type
5. **Model Fallback**: Auto-select different Ollama model jika current model fails
