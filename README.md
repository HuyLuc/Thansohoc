# 🔮 Numerology Chatbot AI

Chatbot thông minh phân tích thần số học với hỗ trợ nhiều LLM providers và RAG.

## ✨ Tính năng

- 🤖 Hỗ trợ nhiều LLM: OpenAI, Gemini, Groq, DeepSeek
- 🔄 Tự động chuyển đổi provider khi gặp lỗi
- 🔑 Quản lý API keys linh động qua UI
- 📚 RAG với kiến thức thần số học
- 💬 Chat interface thân thiện
- 📊 Phân tích chi tiết các chỉ số thần số học

## 🚀 Cài đặt

1. **Clone project và cài đặt dependencies:**
```bash
git clone <your-repo>
cd numerology-chatbot
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

2. **Chạy setup:**
```bash
python scripts/setup.py
```

3. **Thêm dữ liệu thần số học:**
- Đặt file PDF vào `data/raw/pdfs/`
- Đặt file text vào `data/raw/texts/`

4. **Ingest dữ liệu vào vector database:**
```bash
python scripts/ingest_data.py
```

5. **Chạy ứng dụng:**
```bash
streamlit run app/ui/streamlit_app.py
```

## 🔑 Thêm API Keys

### Cách 1: Qua UI (Khuyến nghị)
1. Mở app Streamlit
2. Vào tab "API Keys"
3. Thêm keys cho từng provider

### Cách 2: Qua file config
Chỉnh sửa `configs/api_keys.yaml`:
```yaml
gemini:
  keys:
    - "your-gemini-key-1"
    - "your-gemini-key-2"
  current_index: 0
  enabled: true
```

## 📚 Cách sử dụng

1. **Nhập thông tin cá nhân** ở sidebar
2. **Chọn LLM provider** trong tab Models
3. **Chat** và nhận phân tích chi tiết!

## 🆓 API Keys miễn phí

- **Gemini**: https://makersuite.google.com/app/apikey
- **Groq**: https://console.groq.com/keys
- **DeepSeek**: https://platform.deepseek.com/api_keys

## 📖 Tài liệu

Xem thêm trong thư mục `docs/`

## 🤝 Đóng góp

Pull requests are welcome!

## 📄 License

MIT License
