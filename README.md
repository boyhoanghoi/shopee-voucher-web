# Kho mã Shopee - CSS Voucher Django

Bản Django + HTML/CSS/JS thuần. Trang khách không cần upload hình voucher nữa: admin chỉ nhập nội dung, web tự render thành thẻ voucher giống app Shopee bằng CSS.

## Điểm mới trong bản này

- Bỏ upload hình voucher để giảm lưu trữ và dễ deploy miễn phí.
- Voucher được vẽ bằng HTML/CSS: có phần màu đỏ Shopee, xanh Freeship, xanh biển hoặc tím.
- Admin thay được nội dung hiển thị: dòng giảm chính, đơn tối thiểu, ngày hiệu lực, nhãn “Số lượng có hạn”, thanh sắp hết, chữ nút.
- Trang người dùng vẫn ẩn link thật, chỉ mở qua `/go/<id>/`.
- Mobile hiển thị 2 voucher trên 1 dòng để trang ngắn và dễ lướt hơn.
- Nút “Mua ngay” và “Báo hết” nằm trong từng voucher.
- Báo hết mã vẫn gửi về trang admin `/manage/`.

## Chạy local

```bash
python -m venv .venv
```

### macOS/Linux

```bash
source .venv/bin/activate
```

### Windows

```bash
.venv\Scripts\activate
```

Sau đó cài thư viện và chạy:

```bash
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py loaddata sample_links
python manage.py runserver
```

Mở trang khách:

```txt
http://127.0.0.1:8000/
```

Mở trang admin:

```txt
http://127.0.0.1:8000/manage/
```

Tài khoản admin mặc định:

```txt
Username: vietlep5
Password: 280881vietA
```

## Deploy Render / Koyeb

Build command:

```bash
pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate
```

Start command:

```bash
gunicorn shopee_hub.wsgi:application
```

Biến môi trường nên thêm:

```env
SECRET_KEY=chuoi-bi-mat-that-dai
DEBUG=0
ALLOWED_HOSTS=ten-app.onrender.com
CSRF_TRUSTED_ORIGINS=https://ten-app.onrender.com
ADMIN_USERNAME=vietlep5
ADMIN_PASSWORD=280881vietA
```

Nếu dùng PostgreSQL như Neon/Render Postgres, thêm biến:

```env
DATABASE_URL=postgres://...
```

## Các trường voucher trong admin

- **Kiểu voucher**: Shopee đỏ, Free ship xanh, Xanh biển, Tím nổi bật.
- **Nhãn góc trên**: ví dụ `Số lượng có hạn`, `Limited`, `New User`.
- **Dòng giảm chính**: ví dụ `Giảm 100kđ`, `Giảm tối đa 500kđ`, `giảm 15%`.
- **Dòng phụ**: ví dụ `Giảm tối đa 100kđ`.
- **Điều kiện đơn**: ví dụ `Đơn tối thiểu 0đ`.
- **Hiệu lực**: ví dụ `Có hiệu lực từ 15.05`.
- **Thanh sắp hết (%)**: nhập số 0-100.
- **Chữ nút mở**: ví dụ `Mua ngay`, `Claim`, `Mở Shopee`.

## Cấu trúc chính

```txt
links/
├─ models.py
├─ views.py
├─ urls.py
├─ templates/links/
│  ├─ base.html
│  ├─ index.html
│  ├─ manage_login.html
│  └─ manage_links.html
└─ static/links/
   ├─ css/styles.css
   └─ js/main.js
```

## Cập nhật từ bản cũ

Sau khi thay code mới, chạy:

```bash
python manage.py migrate
```

Migration mới sẽ bỏ trường ảnh voucher và thêm các trường hiển thị voucher CSS. Nếu bạn đang dùng bản cũ có upload ảnh, ảnh cũ trong thư mục `media/` không còn được dùng ở giao diện mới.

## Cập nhật mobile 1 voucher / 1 dòng

Bản này đã chuyển giao diện điện thoại sang 1 voucher trên 1 dòng để chữ lớn hơn, dễ nhìn hơn và không bị chật như bố cục 2 voucher / 1 dòng.
