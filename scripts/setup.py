"""
Setup Script - Khởi tạo dự án Numerology Chatbot
"""
import os
import sys
import yaml
from pathlib import Path


def create_directory_structure():
    """Tạo cấu trúc thư mục"""
    print("📁 Tạo cấu trúc thư mục...")
    
    directories = [
        "data/raw/pdfs",
        "data/raw/texts",
        "data/processed",
        "data/vectordb/chroma",
        "src/data_processing",
        "src/numerology",
        "src/rag",
        "src/llm",
        "src/llm/providers",
        "src/chatbot",
        "app/api",
        "app/ui",
        "scripts",
        "configs",
        "tests",
        "logs"
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        # Tạo __init__.py cho các package Python
        if directory.startswith("src/"):
            init_file = Path(directory) / "__init__.py"
            init_file.touch(exist_ok=True)
    
    print("✅ Đã tạo cấu trúc thư mục")


def create_config_files():
    """Tạo các file cấu hình mẫu"""
    print("⚙️ Tạo file cấu hình...")
    
    # api_keys.yaml
    api_keys_template = {
        'openai': {
            'keys': [],
            'current_index': 0,
            'enabled': True
        },
        'gemini': {
            'keys': [],
            'current_index': 0,
            'enabled': True
        },
        'groq': {
            'keys': [],
            'current_index': 0,
            'enabled': True
        },
        'deepseek': {
            'keys': [],
            'current_index': 0,
            'enabled': True
        }
    }
    
    # models.yaml
    models_config = {
        'default_provider': 'gemini',
        'fallback_order': ['gemini', 'groq', 'deepseek', 'openai'],
        'auto_fallback': True,
        'temperature': 0.7,
        'max_tokens': 2000,
        'provider_settings': {
            'openai': {
                'model': 'gpt-3.5-turbo',
                'temperature': 0.7
            },
            'gemini': {
                'model': 'gemini-pro',
                'temperature': 0.7
            },
            'groq': {
                'model': 'mixtral-8x7b-32768',
                'temperature': 0.7
            },
            'deepseek': {
                'model': 'deepseek-chat',
                'temperature': 0.7
            }
        }
    }
    
    # config.yaml
    main_config = {
        'app': {
            'name': 'Numerology Chatbot',
            'version': '1.0.0',
            'debug': False
        },
        'rag': {
            'chunk_size': 1000,
            'chunk_overlap': 200,
            'top_k': 5,
            'embedding_model': 'sentence-transformers/paraphrase-multilingual-mpnet-base-v2'
        },
        'numerology': {
            'master_numbers': [11, 22, 33],
            'supported_languages': ['vi', 'en']
        }
    }
    
    # Lưu các file
    configs = {
        'configs/api_keys.yaml': api_keys_template,
        'configs/models.yaml': models_config,
        'configs/config.yaml': main_config
    }
    
    for path, content in configs.items():
        with open(path, 'w', encoding='utf-8') as f:
            yaml.dump(content, f, default_flow_style=False, allow_unicode=True)
    
    print("✅ Đã tạo file cấu hình")


def create_env_file():
    """Tạo file .env mẫu"""
    print("🔐 Tạo file .env...")
    
    env_content = """# API Keys - Uncomment và điền API keys của bạn
# Hoặc quản lý qua UI trong tab API Keys

# OpenAI
# OPENAI_API_KEY=sk-...

# Google Gemini
# GOOGLE_API_KEY=...

# Groq
# GROQ_API_KEY=...

# DeepSeek
# DEEPSEEK_API_KEY=...

# App Settings
DEBUG=False
LOG_LEVEL=INFO
"""
    
    env_file = Path(".env")
    if not env_file.exists():
        env_file.write_text(env_content, encoding="utf-8")
        print("✅ Đã tạo file .env")
    else:
        print("⚠️ File .env đã tồn tại, bỏ qua")


def create_gitignore():
    """Tạo .gitignore"""
    print("📝 Tạo .gitignore...")
    
    gitignore_content = """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
env/
ENV/

# Configs chứa API keys
configs/api_keys.yaml
configs/api_usage.json
.env

# Data
data/raw/
data/processed/
data/vectordb/

# Logs
logs/
*.log

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Jupyter
.ipynb_checkpoints/

# Testing
.pytest_cache/
.coverage
htmlcov/
"""
    
    Path(".gitignore").write_text(gitignore_content, encoding="utf-8")
    print("✅ Đã tạo .gitignore")


def create_requirements():
    """Tạo requirements.txt"""
    print("📦 Tạo requirements.txt...")
    
    requirements = """# Core
langchain==0.1.20
langchain-community==0.0.38
langchain-google-genai==1.0.1
langchain-groq==0.0.1

# Vector Store & Embeddings
chromadb==0.4.22
sentence-transformers==2.2.2
faiss-cpu==1.7.4

# LLM Providers
openai==1.10.0
google-generativeai==0.3.2
groq==0.4.2

# Document Processing
pypdf==4.0.0
python-docx==1.1.0
openpyxl==3.1.2

# Web Framework
fastapi==0.109.0
uvicorn[standard]==0.27.0
streamlit==1.31.0
gradio==4.19.0

# Utils
python-dotenv==1.0.0
pydantic==2.5.0
pyyaml==6.0.1
requests==2.31.0

# Optional - Advanced
# torch==2.1.0  # Nếu cần local embeddings nhanh hơn
# transformers==4.36.0
"""
    
    Path("requirements.txt").write_text(requirements, encoding="utf-8")
    print("✅ Đã tạo requirements.txt")


def create_readme():
    """Tạo README.md"""
    print("📖 Tạo README.md...")
    
    readme_content = """# 🔮 Numerology Chatbot AI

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
source venv/bin/activate  # Windows: venv\\Scripts\\activate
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
"""
    
    Path("README.md").write_text(readme_content, encoding="utf-8")
    print("✅ Đã tạo README.md")


def create_sample_data_readme():
    """Tạo hướng dẫn cho thư mục data"""
    readme_content = """# 📚 Thư mục Data

## Cấu trúc

```
data/
├── raw/              # Dữ liệu gốc
│   ├── pdfs/        # File PDF về thần số học
│   └── texts/       # File text (.txt, .md)
├── processed/       # Dữ liệu đã xử lý
└── vectordb/        # Vector database
```

## Hướng dẫn thêm dữ liệu

1. Đặt file PDF hoặc text vào thư mục tương ứng
2. Chạy lệnh ingest:
```bash
python scripts/ingest_data.py
```

## Nguồn dữ liệu đề xuất

- Sách về thần số học (PDF)
- Bài viết chuyên sâu
- Tài liệu giảng dạy
- Case studies

## Lưu ý

- File nên có chất lượng tốt, định dạng rõ ràng
- Tránh file quá lớn (>50MB)
- Nội dung nên bằng tiếng Việt hoặc tiếng Anh
"""
    
    Path("data/README.md").write_text(readme_content, encoding="utf-8")
    print("✅ Đã tạo hướng dẫn cho thư mục data")


def main():
    """Main setup function"""
    print("=" * 60)
    print("🔮 NUMEROLOGY CHATBOT - SETUP")
    print("=" * 60)
    print()
    
    try:
        create_directory_structure()
        create_config_files()
        create_env_file()
        create_gitignore()
        create_requirements()
        create_readme()
        create_sample_data_readme()
        
        print()
        print("=" * 60)
        print("✅ SETUP HOÀN TẤT!")
        print("=" * 60)
        print()
        print("📝 Các bước tiếp theo:")
        print()
        print("1. Cài đặt dependencies:")
        print("   pip install -r requirements.txt")
        print()
        print("2. Thêm API keys:")
        print("   - Chỉnh sửa configs/api_keys.yaml")
        print("   - Hoặc thêm qua UI sau khi chạy app")
        print()
        print("3. Thêm dữ liệu thần số học:")
        print("   - PDF vào data/raw/pdfs/")
        print("   - Text vào data/raw/texts/")
        print()
        print("4. Ingest dữ liệu:")
        print("   python scripts/ingest_data.py")
        print()
        print("5. Chạy ứng dụng:")
        print("   streamlit run app/ui/streamlit_app.py")
        print()
        print("=" * 60)
        
    except Exception as e:
        print(f"\n❌ Lỗi: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()