# 🔮 Numerology Chatbot - Tổng quan Hệ thống

## 📊 Kiến trúc Tổng thể

```
┌─────────────────────────────────────────────────────────┐
│                    USER INTERFACE                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐ │
│  │  Streamlit   │  │   Gradio     │  │   FastAPI    │ │
│  │   Web UI     │  │  (Optional)  │  │  REST API    │ │
│  └──────────────┘  └──────────────┘  └──────────────┘ │
└────────────────────────┬────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────┐
│                 CHATBOT LAYER                           │
│  ┌──────────────────────────────────────────────────┐  │
│  │         NumerologyChatbot (Main Logic)           │  │
│  │  • Quản lý conversation                          │  │
│  │  • Tính toán các chỉ số thần số học              │  │
│  │  • Kết hợp RAG + LLM                             │  │
│  └──────────────────────────────────────────────────┘  │
└────────────────────────┬────────────────────────────────┘
                         │
        ┌────────────────┼────────────────┐
        │                │                │
        ▼                ▼                ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│ NUMEROLOGY   │  │   RAG        │  │    LLM       │
│ CALCULATOR   │  │   LAYER      │  │   MANAGER    │
├──────────────┤  ├──────────────┤  ├──────────────┤
│• Life Path   │  │• Retriever   │  │• Multi-LLM   │
│• Expression  │  │• Vector DB   │  │• Fallback    │
│• Soul Urge   │  │• Embeddings  │  │• API Rotate  │
│• Birthday    │  │• Search      │  │• Error Retry │
└──────────────┘  └──────────────┘  └──────┬───────┘
                         │                  │
                         ▼                  ▼
                  ┌──────────────┐  ┌──────────────┐
                  │  ChromaDB    │  │ API KEY      │
                  │  Vector      │  │ MANAGER      │
                  │  Storage     │  │              │
                  └──────────────┘  └──────────────┘
                                           │
                  ┌────────────────────────┼──────────┐
                  │                        │          │
                  ▼                        ▼          ▼
            ┌──────────┐           ┌──────────┐  ┌──────────┐
            │  Gemini  │           │   Groq   │  │ DeepSeek │
            │   API    │           │   API    │  │   API    │
            └──────────┘           └──────────┘  └──────────┘
```

---

## 🎯 Luồng Hoạt động Chi tiết

### 1️⃣ User Input → Phân tích Thần số học

```
User nhập thông tin
    ↓
NumerologyCalculator.get_all_numbers()
    ↓
Tính toán các chỉ số:
├─ Life Path Number (Số đường đời)
├─ Expression Number (Số biểu đạt)
├─ Soul Urge Number (Số linh hồn)
└─ Birthday Number (Số ngày sinh)
    ↓
Lưu vào session
```

### 2️⃣ User Chat → RAG + LLM Response

```
User đặt câu hỏi
    ↓
NumerologyRAG.query()
    ↓
┌─ Bước 1: Embedding câu hỏi
│  sentence-transformers → vector
│
├─ Bước 2: Similarity Search
│  ChromaDB.similarity_search(k=5)
│  → Lấy top 5 documents liên quan
│
├─ Bước 3: Tạo Context
│  context = combine(retrieved_docs)
│
├─ Bước 4: Build Prompt
│  prompt = SystemMessage + UserInfo + Context + Question
│
└─ Bước 5: LLM Generate
   ModelManager.invoke(prompt)
        ↓
   Retry logic + API rotation nếu lỗi
        ↓
   Response text
```

### 3️⃣ Error Handling & Failover

```
LLM Call Failed?
    ↓
Check error type:
    │
    ├─ Rate Limit (429)?
    │   ↓
    │   Rotate API Key
    │   Retry với key mới
    │
    ├─ Invalid API Key (401/403)?
    │   ↓
    │   Fallback to next provider
    │   (Gemini → Groq → DeepSeek → OpenAI)
    │
    └─ Other error?
        ↓
        Retry 3 times
        ↓
        Return error message
```

---

## 🗂️ Cấu trúc File Chi tiết

### Core Files (Quan trọng nhất)

```
src/
├── llm/
│   ├── api_key_manager.py          ⭐ Quản lý API keys
│   │   └── APIKeyManager
│   │       ├── add_key()           - Thêm key
│   │       ├── remove_key()        - Xóa key
│   │       ├── rotate_key()        - Chuyển key
│   │       └── get_key()           - Lấy key hiện tại
│   │
│   └── model_manager.py            ⭐ Quản lý LLM models
│       └── ModelManager
│           ├── switch_provider()   - Chuyển provider
│           ├── invoke()            - Gọi LLM với retry
│           └── _fallback()         - Auto fallback
│
├── numerology/
│   └── calculator.py               ⭐ Tính toán thần số học
│       └── NumerologyCalculator
│           ├── calculate_life_path()
│           ├── calculate_expression_number()
│           └── calculate_soul_urge()
│
├── rag/
│   ├── vector_store.py             ⭐ Quản lý Vector DB
│   │   └── VectorStoreManager
│   │       ├── create_vectorstore()
│   │       └── load_vectorstore()
│   │
│   └── retriever.py                ⭐ RAG retrieval
│       └── NumerologyRAG
│           └── query()             - Query với context
│
└── chatbot/
    └── bot.py                      ⭐ Main chatbot
        └── NumerologyChatbot
            ├── set_user_info()     - Lưu thông tin user
            ├── chat()              - Chat interface
            └── get_full_analysis() - Phân tích tổng quan
```

### Configuration Files

```
configs/
├── api_keys.yaml          🔑 Lưu API keys (KHÔNG commit)
│   └── Format:
│       provider_name:
│         keys: [key1, key2, ...]
│         current_index: 0
│         enabled: true
│
├── models.yaml            ⚙️ Cấu hình models
│   └── Format:
│       default_provider: gemini
│       fallback_order: [...]
│       provider_settings: {...}
│
└── config.yaml            📋 Cấu hình chung
    └── RAG settings, app settings, etc.
```

### UI Files

```
app/
├── ui/
│   └── streamlit_app.py   🎨 Main Streamlit app
│       ├── render_chat_interface()
│       ├── render_api_key_manager()
│       └── render_model_manager()
│
└── api/                   🔌 REST API (TODO)
    ├── main.py
    └── routes.py
```

### Scripts

```
scripts/
├── setup.py              🚀 Khởi tạo dự án
├── ingest_data.py        📚 Import dữ liệu vào vector DB
└── manage.py             🔧 CLI tool quản lý
```

---

## 💾 Data Flow

### 1. Ingestion Flow (Một lần setup)

```
PDF/Text files
    ↓
DataProcessor.load_documents()
    ↓
RecursiveCharacterTextSplitter
├─ chunk_size: 1000
└─ chunk_overlap: 200
    ↓
List of Document chunks
    ↓
sentence-transformers embedding
    ↓
ChromaDB.add_documents()
    ↓
Vector Database (persisted)
```

### 2. Query Flow (Mỗi lần chat)

```
User question
    ↓
Embedding (same model)
    ↓
ChromaDB.similarity_search()
    ↓
Top K relevant chunks
    ↓
Combine with prompt template
    ↓
LLM generation
    ↓
Response
```

---

## 🔐 Security & Best Practices

### API Key Management

✅ **DO:**
- Lưu keys trong `configs/api_keys.yaml` (gitignored)
- Sử dụng nhiều keys cho mỗi provider
- Auto-rotate khi rate limit
- Mask keys khi hiển thị

❌ **DON'T:**
- Commit keys vào Git
- Hardcode keys trong code
- Share keys publicly
- Dùng keys trong logs

### Error Handling

```python
try:
    response = model.invoke(messages)
except RateLimitError:
    # Auto rotate key
    api_key_manager.rotate_key(provider)
except InvalidAPIKeyError:
    # Auto fallback to next provider
    model_manager._fallback_to_next_provider()
except Exception as e:
    # Retry with exponential backoff
    retry_with_backoff()
```

---

## 🎛️ Configuration Options

### models.yaml - Các tùy chọn

```yaml
# Provider mặc định
default_provider: gemini

# Thứ tự fallback khi lỗi
fallback_order:
  - gemini      # Free & unlimited
  - groq        # Fast & 30 req/min
  - deepseek    # Good for tech
  - openai      # Best quality (paid)

# Tự động chuyển provider khi lỗi
auto_fallback: true

# Temperature cho creativity
temperature: 0.7  # 0.0-2.0

# Max tokens trong response
max_tokens: 2000

# Settings riêng cho từng provider
provider_settings:
  gemini:
    model: gemini-pro
    temperature: 0.7
  groq:
    model: mixtral-8x7b-32768
    temperature: 0.7
```

### config.yaml - RAG Settings

```yaml
rag:
  chunk_size: 1000        # Kích thước mỗi chunk
  chunk_overlap: 200      # Overlap giữa chunks
  top_k: 5               # Số docs retrieve
  embedding_model: sentence-transformers/paraphrase-multilingual-mpnet-base-v2
```

---

## 📊 Performance Tips

### 1. Vector Database Optimization

```python
# Tối ưu ChromaDB
vectorstore = Chroma(
    collection_metadata={
        "hnsw:space": "cosine",
        "hnsw:construction_ef": 200,  # Build quality
        "hnsw:M": 16                  # Connections per node
    }
)
```

### 2. Embedding Cache

```python
# Cache embeddings để tránh tính lại
from functools import lru_cache

@lru_cache(maxsize=1000)
def get_embedding(text: str):
    return embeddings.embed_query(text)
```

### 3. Rate Limit Strategy

```
Multiple API keys + Auto rotate = Không bao giờ bị limit!

Example:
- 3 Gemini keys (unlimited free)
- 2 Groq keys (60 req/min total)
- Tự động rotate khi 429
→ Smooth experience!
```

---

## 🧪 Testing

### Unit Tests

```bash
# Test numerology calculations
pytest tests/test_numerology.py

# Test RAG retrieval
pytest tests/test_rag.py

# Test chatbot
pytest tests/test_chatbot.py

# All tests với coverage
pytest --cov=src tests/
```

### Integration Tests

```bash
# Test end-to-end flow
python -m pytest tests/integration/

# Test API connections
python manage.py test gemini
python manage.py test groq
```

---

## 📈 Monitoring & Logging

### Logging Setup

```python
from loguru import logger

# Logs vào file
logger.add("logs/app_{time}.log", rotation="1 day")

# Log API calls
logger.info(f"API call to {provider} - {model}")

# Log errors
logger.error(f"Error: {error_type} - {error_msg}")
```

### Usage Tracking

```json
// configs/api_usage.json
{
  "gemini": [
    {
      "timestamp": "2024-10-14T10:30:00",
      "action": "rotate",
      "key_index": 1
    }
  ]
}
```

---

## 🚀 Deployment Options

### Option 1: Local (Development)

```bash
streamlit run app/ui/streamlit_app.py
```

### Option 2: Docker

```dockerfile
FROM python:3.10
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["streamlit", "run", "app/ui/streamlit_app.py"]
```

### Option 3: Cloud (Streamlit Cloud)

```
1. Push to GitHub
2. Connect Streamlit Cloud
3. Add secrets (API keys)
4. Deploy!
```

---

## 📝 Roadmap

### Phase 1: Core ✅
- [x] Multi-LLM support
- [x] API key management
- [x] RAG implementation
- [x] Basic UI

### Phase 2: Enhancement 🚧
- [ ] REST API với FastAPI
- [ ] User authentication
- [ ] Database cho user history
- [ ] Export PDF reports

### Phase 3: Advanced 📋
- [ ] Voice input/output
- [ ] Mobile app
- [ ] Multi-language support
- [ ] Custom chart generation

---

## 🤝 Contributing

Xem `CONTRIBUTING.md` để biết thêm chi tiết về:
- Code style guide
- Pull request process
- Testing requirements
- Documentation standards

---

## 📞 Support

- 📖 Documentation: `/docs`
- 🐛 Issues: GitHub Issues
- 💬 Discussions: GitHub Discussions
- 📧 Email: support@example.com

---

**Built with ❤️ for Numerology enthusiasts**