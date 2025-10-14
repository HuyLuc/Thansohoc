# ⚡ Quick Command Reference - Cheat Sheet

## 🚀 Setup Commands

```bash
# Tạo virtual environment
python -m venv venv
source venv/bin/activate          # Linux/Mac
venv\Scripts\activate             # Windows

# Install dependencies
pip install -r requirements.txt

# Khởi tạo project
python scripts/setup.py

# Ingest data
python scripts/ingest_data.py

# Chạy app
streamlit run app/ui/streamlit_app.py
```

---

## 🔑 API Key Management

### Via CLI

```bash
# Xem tất cả keys
python manage.py list

# Xem keys của 1 provider
python manage.py list --provider gemini

# Thêm key mới
python manage.py add gemini YOUR_API_KEY
python manage.py add groq YOUR_GROQ_KEY

# Xóa key
python manage.py remove gemini 0

# Rotate key (chuyển sang key tiếp theo)
python manage.py rotate gemini

# Xem status tổng quan
python manage.py status
```

### Via Config File

```bash
# Chỉnh sửa file
nano configs/api_keys.yaml
# hoặc
code configs/api_keys.yaml
```

```yaml
gemini:
  keys:
    - "AIzaSy..."
    - "AIzaSy..."
  current_index: 0
  enabled: true
```

---

## 🤖 Model Management

```bash
# Xem models của provider
python manage.py models gemini
python manage.py models groq

# Chuyển provider
python manage.py switch gemini
python manage.py switch groq

# Chuyển model cụ thể
python manage.py switch gemini gemini-1.5-pro
python manage.py switch groq mixtral-8x7b-32768

# Test connection
python manage.py test
python manage.py test gemini
```

---

## 💬 Interactive Mode

```bash
# Vào chế độ interactive
python manage.py interactive

# Commands trong interactive mode:
>>> status          # Xem trạng thái
>>> list            # List keys
>>> add gemini KEY  # Thêm key
>>> switch groq     # Chuyển provider
>>> test            # Test connection
>>> help            # Xem hướng dẫn
>>> quit            # Thoát
```

---

## 📚 Data Management

```bash
# Thêm file dữ liệu
cp your_book.pdf data/raw/pdfs/
cp your_article.txt data/raw/texts/

# Ingest vào vector DB
python scripts/ingest_data.py

# Xóa vector DB và rebuild
rm -rf data/vectordb/chroma
python scripts/ingest_data.py

# Backup vector DB
cp -r data/vectordb/chroma data/vectordb/chroma_backup_$(date +%Y%m%d)
```

---

## 🧪 Testing

```bash
# Run all tests
pytest

# Test với coverage
pytest --cov=src tests/

# Test specific file
pytest tests/test_numerology.py

# Test với verbose
pytest -v

# Test và show print
pytest -s
```

---

## 🔧 Development

```bash
# Format code
black src/ app/ scripts/

# Lint code
flake8 src/ app/

# Sort imports
isort src/ app/

# Type checking
mypy src/

# Run all checks
black . && flake8 . && isort . && mypy src/
```

---

## 📊 Monitoring

```bash
# Xem logs
tail -f logs/app_*.log

# Xem API usage
cat configs/api_usage.json | jq

# Monitor real-time
watch -n 5 'python manage.py status'
```

---

## 🎯 Common Workflows

### Workflow 1: Thêm provider mới lần đầu

```bash
# 1. Lấy API key từ website provider
# 2. Thêm key
python manage.py add gemini YOUR_KEY

# 3. Test
python manage.py test gemini

# 4. Switch sang provider mới
python manage.py switch gemini

# 5. Verify
python manage.py status
```

### Workflow 2: Khi bị rate limit

```bash
# Option 1: Thêm key mới
python manage.py add gemini NEW_KEY

# Option 2: Rotate key
python manage.py rotate gemini

# Option 3: Switch provider
python manage.py switch groq
```

### Workflow 3: Setup từ đầu

```bash
# 1. Clone/create project
git clone YOUR_REPO
cd numerology-chatbot

# 2. Setup environment
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 3. Initialize
python scripts/setup.py

# 4. Add API keys
python manage.py add gemini YOUR_KEY
python manage.py add groq YOUR_KEY

# 5. Test
python manage.py test

# 6. Add data (optional)
cp your_data.pdf data/raw/pdfs/
python scripts/ingest_data.py

# 7. Run app
streamlit run app/ui/streamlit_app.py
```

### Workflow 4: Update cấu hình

```bash
# 1. Edit config
nano configs/models.yaml

# 2. Restart app (Ctrl+C rồi run lại)
streamlit run app/ui/streamlit_app.py

# No need to reingest data!
```

---

## 🆘 Troubleshooting Commands

### Problem: App không chạy

```bash
# Check Python version
python --version  # Cần 3.8+

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Check for errors
python -c "import streamlit; print(streamlit.__version__)"
```

### Problem: Không có API key

```bash
# Check current keys
python manage.py list

# Verify config file exists
ls -la configs/api_keys.yaml

# Add key
python manage.py add gemini YOUR_KEY
```

### Problem: RAG không hoạt động

```bash
# Check vector DB exists
ls -la data/vectordb/chroma/

# Rebuild vector DB
rm -rf data/vectordb/chroma
python scripts/ingest_data.py

# Check data files
ls -la data/raw/pdfs/
ls -la data/raw/texts/
```

### Problem: LLM lỗi

```bash
# Test connection
python manage.py test

# Check provider status
python manage.py status

# Try different provider
python manage.py switch groq
```

---

## 🔍 Useful Queries

### Check disk space

```bash
du -sh data/vectordb/
du -sh data/raw/
```

### Count documents

```bash
find data/raw/pdfs -type f | wc -l
find data/raw/texts -type f | wc -l
```

### Check ports

```bash
# Check if port 8501 is in use
lsof -i :8501
# or
netstat -an | grep 8501
```

### Git commands

```bash
# Don't commit secrets!
git status
# Should NOT see:
# - configs/api_keys.yaml
# - .env

# Commit changes
git add .
git commit -m "Your message"
git push
```

---

## 📦 Package Management

```bash
# Update all packages
pip list --outdated
pip install --upgrade package_name

# Freeze current versions
pip freeze > requirements_frozen.txt

# Install from frozen
pip install -r requirements_frozen.txt
```

---

## 🎨 UI Customization

```bash
# Streamlit config
mkdir .streamlit
nano .streamlit/config.toml
```

```toml
[theme]
primaryColor = "#9370DB"
backgroundColor = "#0E1117"
secondaryBackgroundColor = "#262730"
textColor = "#FAFAFA"

[server]
port = 8501
headless = true
```

---

## 🐳 Docker Commands (Optional)

```bash
# Build image
docker build -t numerology-chatbot .

# Run container
docker run -p 8501:8501 numerology-chatbot

# Run with volume (for data persistence)
docker run -p 8501:8501 -v $(pwd)/data:/app/data numerology-chatbot
```

---

## 📝 Environment Variables

```bash
# Set via .env file
echo "OPENAI_API_KEY=sk-..." >> .env
echo "GOOGLE_API_KEY=AIza..." >> .env

# Or set in shell
export OPENAI_API_KEY="sk-..."
export GOOGLE_API_KEY="AIza..."

# Load .env
source .env
```

---

## ⌨️ Keyboard Shortcuts (Streamlit)

```
Trong Streamlit app:

R           - Rerun app
C           - Clear cache
Ctrl+C      - Stop server
```

---

## 🔗 Quick Links

```bash
# Open in browser
open http://localhost:8501              # Mac
start http://localhost:8501             # Windows
xdg-open http://localhost:8501          # Linux

# Open config files
code configs/                           # VS Code
nano configs/api_keys.yaml             # Nano
vim configs/models.yaml                # Vim
```

---

## 💡 Pro Tips

```bash
# 1. Alias cho commands thường dùng
alias nr="python manage.py"
alias nrs="python manage.py status"
alias nrt="python manage.py test"

# 2. Watch mode cho development
nodemon --exec "python scripts/ingest_data.py" --watch data/raw

# 3. Quick backup
tar -czf backup_$(date +%Y%m%d).tar.gz configs/ data/vectordb/

# 4. Find logs
find logs/ -name "*.log" -mtime -1  # Logs từ 1 ngày trước
```

---

**Lưu file này để tham khảo nhanh! 📌**