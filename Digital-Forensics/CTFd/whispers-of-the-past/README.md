# whispers of the past

| | |
|---|---|
| **Nền tảng** | [LearningVN CTF](https://ctf.learningvn.com/challenges#%20whispers%20of%20the%20past-12) |
| **Mảng** | Digital Forensics / Steganography |
| **File đề** | `bug.png` |
| **Công cụ** | `file`, `exiftool`, `strings`, `binwalk`, `zsteg` |
| **Định dạng flag** | `CODE_TOAN_BUG{...}` |

> File đề không được đính kèm trong repo. Bạn có thể tải trực tiếp tại link challenge ở trên.

## Phân tích

### Bước 1: Kiểm tra cơ bản

Trước tiên mình chạy lần lượt các bước kiểm tra quen thuộc với một file ảnh:

```bash
file bug.png
exiftool bug.png
strings bug.png | grep "CODE"
binwalk bug.png
```

![Recon bug.png](images/01-recon.png)

- `file` và `exiftool`: đây là PNG thật (1024x1024, RGBA), metadata không có gì bất thường.
- `strings | grep "CODE"`: không có kết quả, nghĩa là flag không nằm ở dạng plaintext trong file.
- `binwalk`: chỉ thấy header PNG và dữ liệu nén zlib (`IDAT`) như bình thường, không có file nào được nối thêm.

Flag không nằm trong metadata hay ở đuôi file, nên khả năng cao là nó được giấu ngay trong **dữ liệu pixel**.

### Bước 2: Phân tích LSB bằng zsteg

`zsteg` là công cụ chuyên tìm dữ liệu giấu trong các bit thấp (LSB) của ảnh PNG/BMP. Tham số `-a` thử tất cả tổ hợp kênh màu (r, g, b, a), bit plane và thứ tự đọc pixel:

```bash
zsteg -a bug.png
```

> Nếu máy báo `gem: command not found`, cài Ruby trước (`sudo apt install ruby`) rồi mới chạy `sudo gem install zsteg`.

![zsteg -a bug.png](images/02-zsteg.png)

Trong kết quả có hai dòng đáng chú ý:

- Đầu danh sách: `FLAG=CODE_TOAN_BUG{Very-GOOD-BLueTEAm!}`
- Cuối danh sách: `}!mAETeuLB-DOOG-yreV{GUB_NAOT_EDOC=GALF`

Dòng thứ hai chính là dòng đầu bị **đảo ngược**: khi zsteg đọc pixel theo thứ tự ngược lại thì chuỗi cũng bị lật. Đảo lại là ra flag:

```bash
echo '}!mAETeuLB-DOOG-yreV{GUB_NAOT_EDOC=GALF' | rev
```

Phần lớn các dòng còn lại (`MPEG ADTS`, `AIX core file`, `ddis/ddif`...) là kết quả nhận nhầm: lệnh `file` đoán bừa định dạng khi đọc dữ liệu ngẫu nhiên, nên có thể bỏ qua.

## Flag

```text
CODE_TOAN_BUG{Very-GOOD-BLueTEAm!}
```

## Bài học rút ra

- Nên làm theo thứ tự `file` → `exiftool` → `strings` → `binwalk` → `zsteg`/`stegsolve`. Các bước nhanh và đơn giản không ra thì mới chuyển sang phân tích pixel.
- Với PNG/BMP, nên chạy `zsteg -a` khi đã loại trừ metadata và dữ liệu nối đuôi. Với JPEG thì dùng `steghide` hoặc `stegseek`.
- Kết quả zsteg có rất nhiều kết quả nhận nhầm, nên tập trung vào các dòng `text:` đọc được. Chuỗi trông như bị lật thì thử `rev`.
