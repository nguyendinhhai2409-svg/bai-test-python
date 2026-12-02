# Bài 2: Website quản lý ghi chú (Django 5.2 LTS)

## Yêu cầu
- Python 3.10 trở lên

## Cài đặt
```bash
python -m venv venv
venv\Scripts\activate        # macOS/Linux: source venv/bin/activate
cd source
pip install -r requirements.txt
```

## Chạy chương trình
```bash
python manage.py runserver
```
Mở trình duyệt tại http://127.0.0.1:8000/

## Chức năng
- Thêm ghi chú (Title và Content không được để trống).
- Xóa ghi chú.
- Dữ liệu lưu trong Python list, không dùng database. Khi khởi động lại server, danh sách trở về 2 ghi chú mẫu.