# nightcore

| | |
|---|---|
| **Nền tảng** | [ImaginaryCTF 2025](https://github.com/ImaginaryCTF/ImaginaryCTF-2025-Challenges/tree/main/Forensics/nightcore) |
| **Mảng** | Digital Forensics |
| **File đề** | [`dist/nightcore.mp3`](dist/nightcore.mp3), [`dist/Grid frequency data - BB.xlsx`](dist/Grid%20frequency%20data%20-%20BB.xlsx) |
| **Script giải** | [`challenge/solve.py`](challenge/solve.py) |
| **Công cụ** | `file`, `exiftool`, `strings`, `binwalk`, `xxd`, `ffmpeg`, Python (`numpy`, `scipy`, `pandas`) |
| **Định dạng flag** | `ictf{...}` |

## Đề bài

> Squidward made an important internet announcement at some point in history. Can you find out the timestamp for when he said that? The flag format is `ictf{12345678}` where `12345678` is the POSIX timestamp. By the way, Bikini Bottoms run at 50Hz mains.

## Phân tích

### Bước 1: Kiểm tra file âm thanh

Đầu tiên mình kiểm tra nhanh `nightcore.mp3` bằng các công cụ cơ bản để xem có giấu chuỗi, metadata hay file nối đuôi không:

```bash
strings nightcore.mp3 | grep "ictf"
file nightcore.mp3
exiftool nightcore.mp3
binwalk nightcore.mp3
xxd -b nightcore.mp3 | head -n 20
xxd -b nightcore.mp3 | tail -n 20
```

![Kiểm tra cơ bản nightcore.mp3](images/01-recon.png)

![Kiểm tra đầu và cuối file bằng xxd](images/02-xxd.png)

File chỉ là một đoạn MP3 mono dài khoảng 11 giây, metadata và cấu trúc frame bình thường, soi phổ tần số toàn dải cũng không có chữ hay hình vẽ giấu bên trong.

Đọc kỹ lại đề bài thì có gợi ý rất rõ ở câu cuối: `Bikini Bottoms run at 50Hz mains`, kèm theo yêu cầu tìm POSIX timestamp lúc đoạn âm thanh được thu. Đây là dạng bài **ENF Analysis (Electric Network Frequency)**: tần số điện lưới xoay chiều 50 Hz ngoài thực tế luôn dao động nhẹ theo thời gian, và tiếng ù nền (hum) quanh mốc 50 Hz thường bị thu lẫn vào bản ghi âm. Nếu đo được tần số này trong file nhạc rồi đối chiếu với dữ liệu lịch sử lưới điện thì sẽ tìm được thời điểm ghi âm.

### Bước 2: Tách tần số điện lưới (ENF) từ bản ghi

Mình dùng `ffmpeg` đổi file MP3 sang WAV để đưa vào Python xử lý cho tiện:

```bash
ffmpeg -i dist/nightcore.mp3 challenge/nightcore.wav
```

Khi vẽ thử spectrogram ở dải tần thấp (`40 - 250 Hz`), có thể thấy ngay một vạch sáng nằm ngang kéo dài suốt đoạn âm thanh, nằm ngay sát dưới mốc `50 Hz`:

![Phổ tần số thấp quanh mốc 50 Hz](challenge/enf_check.png)

Để lấy giá trị chính xác của vạch này, mình chạy biến đổi Fourier nhanh (FFT) trên toàn bộ tín hiệu 11 giây và tìm đỉnh có biên độ lớn nhất trong vùng `45 - 55 Hz`. Kết quả thu được đỉnh ở **`49.3636 Hz`**.

### Bước 3: Đối chiếu với dữ liệu lưới điện

Trong bảng dữ liệu lưới điện [`dist/Grid frequency data - BB.xlsx`](dist/Grid%20frequency%20data%20-%20BB.xlsx) có hai cột là `unix epoc` (ghi mỗi 10 giây) và `Bikini Bottoms` (tần số điện lưới tương ứng).

Mình dùng nội suy tuyến tính để tìm những chỗ tần số đi qua mốc `49.3636 Hz`. Vì tần số dao động lên xuống dạng sóng nên có hai vị trí khớp (một ở nhánh tần số đang giảm và một ở nhánh đang tăng). Đối chiếu ở nhánh giảm sẽ ra đúng mốc thời gian `1731129360`.

Toàn bộ bước vẽ spectrogram, tính FFT và tra bảng Excel mình gom vào script [`challenge/solve.py`](challenge/solve.py):

```bash
python3 challenge/solve.py
```

## Flag

```text
ictf{1731129360}
```

## Bài học rút ra

- Với các bài audio forensics mà đề nhắc tới tần số điện (`50Hz` / `60Hz` mains) và hỏi thời điểm ghi âm, hướng đi gần như chắc chắn là phân tích tín hiệu nền **ENF** quanh dải 50/60 Hz.
- Khi soi spectrogram toàn dải (0 - 22 kHz) sẽ rất khó thấy tín hiệu ENF; nên giới hạn trục tần số về vùng thấp (khoảng 40 - 100 Hz) rồi dùng FFT trên toàn đoạn để lấy đỉnh chính xác nhất.
