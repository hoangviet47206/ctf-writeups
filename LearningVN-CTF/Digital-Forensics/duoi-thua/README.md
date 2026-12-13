# Đuôi thừa

| | |
|---|---|
| **Nền tảng** | [LearningVN CTF](https://ctf.learningvn.com/challenges#%C4%90u%C3%B4i%20th%E1%BB%ABa-114) |
| **Mảng** | Digital Forensics |
| **File đề** | `banner.png` |
| **Công cụ** | `strings` |
| **Định dạng flag** | `CODE_TOAN_BUG{...}` |

> File đề không được đính kèm trong repo. Bạn có thể tải trực tiếp tại link challenge ở trên.

## Phân tích

Một file PNG hợp lệ luôn kết thúc bằng chunk `IEND`. Trình xem ảnh đọc tới `IEND` là dừng, nên mọi byte nằm **sau** `IEND` đều bị bỏ qua: ảnh vẫn mở bình thường nhưng dữ liệu thừa vẫn nằm trong file. Đây chính là "đuôi thừa" mà tên bài nhắc tới.

Chạy `strings` để xem các chuỗi trong file:

```bash
strings banner.png
```

![strings banner.png](images/01-strings-banner.png)

Thứ tự các chuỗi khớp đúng cấu trúc PNG: `IHDR` → `IDAT` → `IEND`. Nhưng sau `IEND` vẫn còn dòng `--- hidden ---` và flag, tức là dữ liệu đã được nối thêm vào cuối file ảnh.

## Flag

```text
CODE_TOAN_BUG{data_after_the_image}
```

## Bài học rút ra

- Với PNG, kiểm tra xem sau chunk `IEND` có dữ liệu gì không. Với JPEG thì kiểm tra sau marker `FF D9`.
- Có thể xem trực tiếp phần đuôi bằng `xxd banner.png | tail`.
- Nếu phần nối thêm là cả một file (zip, ảnh khác...) thay vì chữ, dùng `binwalk -e` hoặc `foremost` để tách ra.
