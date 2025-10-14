# 🚀 Quick Start Guide - Numerology Chatbot

## 📋 Yêu cầu hệ thống

- Python 3.8+
- RAM: 4GB+ 
- Disk: 2GB+ (cho vector database)

## ⚡ Cài đặt nhanh (5 phút)

### Bước 1: Setup project

```bash
# Clone hoặc tạo thư mục mới
mkdir numerology-chatbot
cd numerology-chatbot

# Tạo virtual environment
python -m venv venv

# Activate venv
source venv/bin/activate  # Linux/Mac
# hoặc
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt
```

### Bước 2: Khởi tạo cấu trúc

```bash
# Chạy setup script
python scripts/setup.py
```

### Bước 3: Thêm API Keys (Chọn 1 trong 3 cách)

#### 🔥 Cách 1: Qua UI (Đơn giản nhất)

```bash
# Chạy app
streamlit run app/ui/streamlit_app.py

# Vào tab "API Keys" và thêm keys
```

#### 🔥 Cách 2: Qua CLI

```bash
# Thêm Gemini key (FREE & UNLIMITED!)
python manage.py add gemini YOUR_GEMINI_API_KEY

# Thêm Groq key
python manage.py add groq YOUR_GROQ_API_KEY

# Kiểm tra status
python manage.py status

# Test connection
python manage.py test gemini
```

#### 🔥 Cách 3: Chỉnh sửa file config

Mở `configs/api_keys.yaml`:

```yaml
gemini:
  keys:
    - "AIzaSy..."  # Key 1
    - "AIzaSy..."  # Key 2 (backup)
  current_index: 0
  enabled: true

groq:
  keys:
    - "gsk_..."
  current_index: 0
  enabled: true
```

### Bước 4: Thêm dữ liệu thần số học (Optional)

```bash
# Copy file PDF/text vào thư mục
cp your_numerology_books.pdf data/raw/pdfs/
cp your_articles.txt data/raw/texts/

# Ingest vào vector database
python scripts/ingest_data.py
```

### Bước 5: Chạy ứng dụng 🎉

```bash
streamlit run app/ui/streamlit_app.py
```

Mở browser tại: `http://localhost:8501`

---

## 🆓 Lấy API Keys MIỄN PHÍ

### 1. Google Gemini (⭐ KHUYẾN NGHỊ - Unlimited Free!)

```
URL: https://makersuite.google.com/app/apikey

Ưu điểm:
✅ Hoàn toàn miễn phí
✅ Không giới hạn requests
✅ Chất lượng tốt
✅ Hỗ trợ tiếng Việt tốt
```

**Cách lấy:**
1. Truy cập link trên
2. Đăng nhập Google
3. Click "Create API Key"
4. Copy key

### 2. Groq (⚡ Nhanh nhất - 30 req/min free)

```
URL: https://console.groq.com/keys

Ưu điểm:
✅ Tốc độ siêu nhanh
✅ 30 requests/phút free
✅ Nhiều models: Mixtral, Llama 3
```

### 3. DeepSeek (💡 Tốt cho coding)

```
URL: https://platform.deepseek.com/api_keys

Ưu điểm:
✅ Free tier tốt
✅ Giá rẻ nếu mua
✅ Tốt cho các task kỹ thuật
```

### 4. OpenAI (💰 Trả phí nhưng tốt nhất)

```
URL: https://platform.openai.com/api-keys

Lưu ý:
❌ Cần thêm tiền vào tài khoản
💵 ~$5 dùng được khá lâu
```

---

## 🎯 Sử dụng cơ bản

### 1. Qua Web UI

```bash
streamlit run app/ui/streamlit_app.py
```

**Workflow:**
1. Nhập tên + ngày sinh ở Sidebar
2. Click "🔮 Phân tích"
3. Xem các chỉ số thần số học
4. Chat để hỏi chi tiết!

### 2. Qua CLI (Cho power users)

```bash
# Interactive mode
python manage.py interactive

>>> status                    # Xem trạng thái
>>> list                      # Xem keys
>>> switch gemini            # Chuyển sang Gemini
>>> test                     # Test kết nối
>>> quit                     # Thoát
```

### 3. Thay đổi Model nhanh

```bash
# Qua CLI
python manage.py switch gemini gemini-1.5-pro
python manage.py switch groq mixtral-8x7b-32768

# Hoặc qua UI: Tab "Models" → Chọn provider → Chọn model → Áp dụng
```

---

## 💡 Tips & Tricks

### 1. Sử dụng nhiều API keys

**Tại sao?** Free tier thường có rate limit. Nhiều keys = không bị gián đoạn!

```bash
# Thêm nhiều keys cho cùng 1 provider
python manage.py add gemini KEY_1
python manage.py add gemini KEY_2
python manage.py add gemini KEY_3

# Auto rotate khi rate limit
# Hệ thống tự động chuyển sang key khác!
```

### 2. Cấu hình Auto-fallback

File `configs/models.yaml`:

```yaml
auto_fallback: true  # Tự động chuyển provider khi lỗi
fallback_order:
  - gemini      # Try Gemini trước
  - groq        # Nếu fail → Groq
  - deepseek    # Nếu fail → DeepSeek
  - openai      # Cuối cùng → OpenAI
```

### 3. Tối ưu Temperature

```yaml
# Phân tích chính xác: temperature = 0.3-0.5
# Sáng tạo hơn: temperature = 0.7-0.9
# Rất sáng tạo: temperature = 1.0+

provider_settings:
  gemini:
    temperature: 0.7  # Cân bằng
```

### 4. Rotate keys thủ công

```bash
# Khi bị rate limit
python manage.py rotate gemini

# Hoặc trong code
st.button("🔄 Rotate Key")
```

---

## 🔧 Troubleshooting

### ❌ Lỗi: "No API key found"

**Giải pháp:**
```bash
# Kiểm tra keys
python manage.py list

# Thêm key
python manage.py add gemini YOUR_KEY

# Test
python manage.py test gemini
```

### ❌ Lỗi: "Rate limit exceeded"

**Giải pháp:**
```bash
# Thêm thêm keys
python manage.py add gemini KEY_2
python manage.py add gemini KEY_3

# Hoặc chuyển provider
python manage.py switch groq
```

### ❌ Lỗi: "Module not found"

**Giải pháp:**
```bash
# Cài lại dependencies
pip install -r requirements.txt --upgrade

# Hoặc cài từng package
pip install langchain langchain-google-genai streamlit
```

### ❌ ChromaDB lỗi

**Giải pháp:**
```bash
# Xóa và tạo lại
rm -rf data/vectordb/chroma
python scripts/ingest_data.py
```

---

## 📚 Ví dụ sử dụng

### Ví dụ 1: Phân tích cơ bản

```
Input:
- Tên: Nguyễn Văn A
- Ngày sinh: 15/08/1990

Câu hỏi: "Phân tích tính cách của tôi"

Bot sẽ:
1. Tính các chỉ số (Life Path, Expression, Soul Urge...)
2. Tìm kiếm kiến thức liên quan trong RAG
3. Tạo phân tích chi tiết kết hợp AI + RAG
```

### Ví dụ 2: Tư vấn nghề nghiệp

```
Câu hỏi: "Nghề nghiệp nào phù hợp với tôi?"

Bot phân tích dựa trên:
- Số đường đời
- Số biểu đạt
- Kiến thức về nghề nghiệp phù hợp với từng số
```

### Ví dụ 3: Tương hợp

```
Trong sidebar:
- Click "Phân tích tương hợp"
- Nhập thông tin người khác
- Nhận phân tích mức độ hòa hợp
```

---

## 🚀 Advanced Usage

### Custom Prompt Template

File `src/rag/retriever.py`:

```python
def create_prompt_template(self):
    template = """
    Bạn là chuyên gia Thần số học...
    
    [Tùy chỉnh prompt của bạn]
    """
    return PromptTemplate(...)
```

### API Usage (FastAPI)

```bash
# TODO: Implement REST API
uvicorn app.api.main:app --reload
```

### Batch Processing

```python
# Process nhiều người cùng lúc
from src.chatbot.bot import NumerologyChatbot

bot = NumerologyChatbot(model_manager)

people = [
    {"name": "Person 1", "birthdate": "01/01/1990"},
    {"name": "Person 2", "birthdate": "15/06/1985"},
]

for person in people:
    bot.set_user_info(person['name'], person['birthdate'])
    analysis = bot.get_full_analysis()
    print(analysis)
```

---

## 📞 Hỗ trợ

- 📖 Docs: Xem README.md
- 🐛 Issues: Báo lỗi qua GitHub Issues
- 💬 Questions: Discussion tab

---

## ✅ Checklist hoàn thành setup

- [ ] Đã cài đặt Python 3.8+
- [ ] Đã tạo virtual environment
- [ ] Đã install requirements
- [ ] Đã chạy setup.py
- [ ] Đã thêm ít nhất 1 API key
- [ ] Đã test connection thành công
- [ ] (Optional) Đã thêm dữ liệu thần số học
- [ ] Đã chạy được Streamlit app
- [ ] Đã thử chat và nhận phản hồi

**Nếu tất cả ✅ → Bạn đã sẵn sàng! 🎉**