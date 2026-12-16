# cat bomb!

| | |
|---|---|
| **Nền tảng** | [LA CTF 2026](https://github.com/uclaacm/lactf-archive/tree/main/2026/misc/cat-bomb) |
| **Mảng** | Misc / OSINT |
| **File đề** | [`dist/cat-bomb.jpeg`](dist/cat-bomb.jpeg) |
| **Công cụ** | `file`, `exiftool`, `strings`, `binwalk`, `xxd`, Google Maps / Street View |
| **Định dạng flag** | `lactf{LAT,LONG}` |

## Đề bài

> I was hiking in the woods when I stumbled across this amazing thing: thousands of these orange structures! I stopped to take a photo but then this cat *had* to photo bomb my otherwise perfect photo with it's tail! Can you find where this photo was taken?
>
> Move to the exact location where this photo was taken in Google Street View, and then submit the coordinates (latitude and longitude) from the url in the format `lactf{LAT,LONG}`.

## Phân tích

### Bước 1: Kiểm tra nhanh file ảnh

Theo thói quen, mình chạy một lượt các lệnh kiểm tra cơ bản trên [`dist/cat-bomb.jpeg`](dist/cat-bomb.jpeg) để xem có dữ liệu ẩn hay tọa độ GPS trong EXIF không:

```bash
file cat-bomb.jpeg
exiftool cat-bomb.jpeg
strings cat-bomb.jpeg | grep "lactf"
binwalk cat-bomb.jpeg
xxd cat-bomb.jpeg | head -n 20
xxd cat-bomb.jpeg | tail -n 20
```

Kết quả cho thấy đây là file JPEG bình thường (`768x1024`), chỉ có Apple Display P3 ICC profile, không có GPS trong metadata, không có file nối đuôi sau `FF D9`. Như vậy bài này thuần **OSINT / Geolocation**, cần tìm chính xác vị trí chụp ảnh trên Google Street View như ví dụ trong đề bài.

### Bước 2: Nhận diện địa điểm từ hình ảnh

Mở ảnh [`dist/cat-bomb.jpeg`](dist/cat-bomb.jpeg) lên thì thấy hàng nghìn cổng gỗ màu cam đỏ xếp nối tiếp nhau dọc theo lối đi bộ trên núi, kèm chữ Nhật khắc trên các cột trụ:

![Ảnh đề cat-bomb.jpeg](dist/cat-bomb.jpeg)

Đây là hình ảnh rất đặc trưng của **đền Fushimi Inari-taisha** (伏見稲荷大社) ở Kyoto, Nhật Bản, nổi tiếng với hàng nghìn cổng Torii (Senbon Torii) dẫn lên núi Inari:

![Nhận diện đền Fushimi Inari-taisha tại Kyoto](images/01-fushimi-inari.png)

### Bước 3: Khoanh vùng và tìm chính xác điểm chụp trên Street View

Mình mở Google Maps tìm tới khu vực đường đi bộ có cổng Torii của **Fushimi Inari-taisha** (Kyoto) để bật lớp **Google Street View**:

![Khoanh vùng khu vực đền Fushimi Inari-taisha trên Google Maps](images/02-google-maps-area.png)

Để tìm đúng góc máy thay vì đi dò mù cả tuyến đường núi dài, mình bám vào các chi tiết cố định trong ảnh gốc:

- Đường đi có đoạn cua nhẹ sang trái, bên phải có cột ống sắt nhỏ và bậc đá thấp.
- Trên các cột Torii bên trái có khắc khá rõ tên đơn vị đóng góp như `株式会社 日光印刷出版社` (ở cột thứ hai tính từ góc trái ảnh) và `井上秀人歯科`.

Lần theo tuyến Street View dọc các dãy cổng Torii của đền Fushimi Inari-taisha và đối chiếu lại đoạn đường cua cùng chữ khắc `株式会社 日光印刷出版社` trên cột bên trái, mình tìm được đúng vị trí chụp ảnh:

![Vị trí chính xác trên Google Street View](images/03-street-view-location.png)

URL của vị trí này trên Google Maps:

```text
https://www.google.com/maps/@34.9681588,135.7772502,79a,90y,261.53h,77.79t/...
```

Tọa độ `LAT,LONG` lấy trực tiếp từ URL là `34.9681588,135.7772502`.

## Flag

```text
lactf{34.9681588,135.7772502}
```

## Bài học rút ra

- Với bài ảnh OSINT/Geolocation, vẫn nên kiểm tra nhanh `exiftool` trước phòng trường hợp còn sót tọa độ GPS; nếu EXIF đã bị xóa sạch thì chuyển sang tìm địa danh lớn trước (reverse image search / nhận diện kiến trúc), sau đó mới thu hẹp trên Google Street View.
- Ở những địa điểm có cấu trúc lặp đi lặp lại giống nhau như hàng nghìn cổng Torii ở Fushimi Inari, các dòng chữ khắc riêng trên cột trụ (như tên công ty/người cúng dường) kết hợp với độ cong của lối đi là dấu mốc chính xác nhất để xác định đúng điểm đứng.
