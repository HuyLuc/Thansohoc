# 📱 Hướng dẫn sử dụng ứng dụng UI

## 🔮 Tổng quan

Có 2 giao diện khác nhau:

### 1. **Giao diện Người dùng** (`streamlit_user_app.py`)
- ✅ Đơn giản, dễ sử dụng
- ✅ Giao diện đẹp với gradient
- ✅ Tập trung vào trải nghiệm chat
- ✅ Không hiển thị phần quản lý kỹ thuật
- 👥 **Dành cho**: Người dùng cuối

### 2. **Giao diện Admin** (`streamlit_admin_app.py`)
- 🔧 Quản lý API Keys đầy đủ
- 🔧 Chọn và cấu hình models
- 🔧 Theo dõi và debug
- 👨‍💻 **Dành cho**: Quản trị viên, Developer

---

## 🚀 Cách chạy

### Chạy giao diện Người dùng (User)

```bash
streamlit run app/ui/streamlit_user_app.py
```

**URL**: http://localhost:8501

**Mô tả**: Giao diện đơn giản, thân thiện cho người dùng cuối. Chỉ cần nhập thông tin và chat!

---

### Chạy giao diện Admin

```bash
streamlit run app/ui/streamlit_admin_app.py
```

**URL**: http://localhost:8501

**Mô tả**: Giao diện đầy đủ với tất cả tính năng quản lý.

---

## 🎨 So sánh 2 giao diện

### User Interface
| Tính năng | Có |
|-----------|-----|
| Nhập thông tin cá nhân | ✅ |
| Hiển thị chỉ số | ✅ |
| Chat với AI | ✅ |
| Gợi ý câu hỏi | ✅ |
| Quản lý API Keys | ❌ |
| Cấu hình Models | ❌ |
| Debug info | ❌ |

### Admin Interface
| Tính năng | Có |
|-----------|-----|
| Tất cả tính năng User | ✅ |
| Quản lý API Keys | ✅ |
| Chọn Provider | ✅ |
| Cấu hình Models | ✅ |
| Rotate Keys | ✅ |
| Debug info | ✅ |

---

## 💡 Gợi ý

### Cho người dùng cuối
- Chạy: `streamlit run app/ui/streamlit_user_app.py`
- Trải nghiệm đơn giản, tập trung vào chat

### Cho quản trị viên
- Chạy: `streamlit run app/ui/streamlit_admin_app.py`
- Đầy đủ tính năng quản lý và cấu hình

### Deploy lên server
- User app trên port 8501 (công khai)
- Admin app trên port 8502 (nội bộ/được bảo vệ)

---

## 🎨 Tính năng chính

### User Interface
1. **Giao diện đẹp**: Gradient background, animations
2. **Nhập thông tin đơn giản**: Form rõ ràng, dễ hiểu
3. **Hiển thị chỉ số đẹp mắt**: Số lớn, dễ nhìn
4. **Gợi ý câu hỏi**: Nút bấm nhanh
5. **Chat tự nhiên**: Giao diện chat hiện đại

### Admin Interface
1. **Quản lý API Keys**: Thêm, xóa, chọn keys
2. **Chọn Model**: Switch giữa providers
3. **Cấu hình**: Temperature, max tokens
4. **Monitoring**: Xem logs và debug info
5. **Auto-fallback**: Tự động chuyển provider

---

## 📝 Lưu ý

- Cả 2 giao diện đều dùng chung `session_state`
- API Keys được lưu chung trong `configs/api_keys.yaml`
- Có thể mở 2 browser tabs với 2 giao diện khác nhau cùng lúc
- User app ẩn đi phần kỹ thuật để tránh nhầm lẫn

---

## 🔗 Quick links

- 📖 [QUICK_START_GUIDE.md](../../../QUICK_START_GUIDE.md) - Hướng dẫn bắt đầu nhanh
- 📖 [README.md](../../../README.md) - Tổng quan dự án
- 📖 [TONG_QUAN_HT.md](../../../TONG_QUAN_HT.md) - Tổng quan hệ thống



