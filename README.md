# Thansohoc Project

## Pipeline tổng thể
1. Crawl & tải PDF sách thần số học từ nhasachmienphi.com bằng Playwright (Node.js).
2. Trích xuất text từ PDF, lưu metadata bằng Python.
3. Tạo embedding và tìm kiếm nội dung sách với Chroma (Python, local).

## Cấu trúc thư mục
- `data/pdf/`: Lưu file PDF đã tải về
- `data/text/`: Lưu text trích xuất từ PDF
- `data/chroma/`: Lưu dữ liệu embedding Chroma local
- `script/crawl/`: Script Playwright (Node.js) để crawl & tải PDF
- `script/process/`: Script Python để trích xuất text, lưu metadata, tạo embedding, tìm kiếm

## Hướng dẫn cài đặt và sử dụng sẽ được bổ sung trong từng script.
