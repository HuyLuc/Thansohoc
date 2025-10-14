# 📚 Thư mục Data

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
