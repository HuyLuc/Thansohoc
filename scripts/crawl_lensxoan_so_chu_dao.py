import requests
from bs4 import BeautifulSoup
import os
import pathlib

URL = "https://lensxoan.vn/blogs/news/cach-tinh-so-chu-dao-va-y-nghia-cua-cac-con-so-trong-than-so-hoc?srsltid=AfmBOoqvcRbG42GCBhwOXQmYToGtRJlkYLhD25dtermph5cUsTabVGmO"
BASE_DIR = pathlib.Path(__file__).parent.parent.resolve()
SAVE_DIR = str(BASE_DIR / "data" / "raw" / "texts")
os.makedirs(SAVE_DIR, exist_ok=True)

response = requests.get(URL)
soup = BeautifulSoup(response.text, "html.parser")

title = soup.find("title").get_text(strip=True)
content = ""
# lensxoan.vn: nội dung thường nằm trong class 'entry-content', 'post-content', 'content', 'article-content', 'content-detail', hoặc 'rte'
main_content = (soup.find(class_="entry-content") or 
                soup.find(class_="post-content") or 
                soup.find(class_="content") or 
                soup.find(class_="article-content") or 
                soup.find(class_="content-detail") or 
                soup.find(class_="rte"))
if main_content:
    content = main_content.get_text("\n", strip=True)
else:
    content = soup.get_text("\n", strip=True)

safe_title = title.replace(" ", "_").replace("/", "_").replace("|", "_")[:50]
filename = f"{safe_title}.txt"
filepath = os.path.join(SAVE_DIR, filename)

with open(filepath, "w", encoding="utf-8") as f:
    f.write(f"{title}\n\n{content}")

print(f"Đã lưu: {filepath}")
