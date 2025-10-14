# Script: crawl_thayphongvu_sontung.py
# Mục đích: Lấy nội dung bài phân tích thần số học ca sĩ Sơn Tùng MTP từ thayphongvu.com và lưu vào data/raw/texts/

import requests
from bs4 import BeautifulSoup
import os

URL = "https://thayphongvu.com/nguoi-noi-tieng/xem-than-so-hoc-ca-si-son-tung-mtp/"

import pathlib
BASE_DIR = pathlib.Path(__file__).parent.parent.resolve()
SAVE_DIR = str(BASE_DIR / "data" / "raw" / "texts")
os.makedirs(SAVE_DIR, exist_ok=True)
# Đảm bảo thư mục lưu tồn tại
os.makedirs(SAVE_DIR, exist_ok=True)

response = requests.get(URL)
soup = BeautifulSoup(response.text, "html.parser")

# Lấy tiêu đề bài viết
title = soup.find("title").get_text(strip=True)
# Lấy nội dung chính (thường nằm trong class 'entry-content' hoặc 'post-content')
content = ""
main_content = soup.find(class_="entry-content") or soup.find(class_="post-content")
if main_content:
    content = main_content.get_text("\n", strip=True)
else:
    content = soup.get_text("\n", strip=True)

# Tạo tên file an toàn
safe_title = title.replace(" ", "_").replace("/", "_").replace("|", "_")[:50]
filename = f"{safe_title}.txt"
filepath = os.path.join(SAVE_DIR, filename)

with open(filepath, "w", encoding="utf-8") as f:
    f.write(f"{title}\n\n{content}")

print(f"Đã lưu: {filepath}")
