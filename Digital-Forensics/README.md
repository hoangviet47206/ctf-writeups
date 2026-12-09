# Digital Forensics

Writeup các bài CTF mảng **Digital Forensics**: phân tích file, metadata, steganography, audio, Windows Registry và network forensics.

> 📌 **Tra cứu nhanh khi làm bài:** [Digital Forensics Cheatsheet (Nhận diện -> Hướng đi)](CHEATSHEET.md)

## Danh sách bài

### [LearningVN CTF](https://ctf.learningvn.com/challenges)

| Challenge | Chủ đề | Công cụ |
|---|---|---|
| [Chuỗi Ẩn](CTFd/chuoi-an/) | Chuỗi hardcode trong binary | `strings` |
| [you can see me ??](CTFd/you-can-see-me/) | Chuỗi hardcode trong ELF | `strings` |
| [Ảnh biết nói](CTFd/anh-biet-noi/) | Metadata PNG (chunk `tEXt`) | `strings`, `exiftool` |
| [Đuôi thừa](CTFd/duoi-thua/) | Dữ liệu nối sau `IEND` của PNG | `strings` |
| [Lời nhắn cuối file](CTFd/loi-nhan-cuoi-file/) | ZIP comment | `unzip` |
| [whispers of the past](CTFd/whispers-of-the-past/) | LSB steganography | `binwalk`, `zsteg` |
| [Bắt gói tin](CTFd/bat-goi-tin/) | HTTP plaintext trong pcap | Wireshark |
| [Shadow of the Intruder](CTFd/shadow-of-the-intruder/) | Network forensics, flag chia 3 mảnh | Wireshark |

### [ImaginaryCTF 2025](https://github.com/ImaginaryCTF/ImaginaryCTF-2025-Challenges)

| Challenge | Chủ đề | Công cụ |
|---|---|---|
| [dinosaur](ImaginaryCTF-2025/dinosaur/) | Text mosaic, Spectral Clustering & khôi phục QR | Python (`numpy`), `zbarimg` |
| [nightcore](ImaginaryCTF-2025/nightcore/) | Audio forensics, phân tích tần số điện lưới (ENF) | `ffmpeg`, Python (`numpy`, `scipy`, `pandas`) |
| [obfuscated-1](ImaginaryCTF-2025/obfuscated-1/) | Windows Registry (`NTUSER.DAT`), giải mã mật khẩu TightVNC | `strings`, `hivexsh`, `openssl` |

## Checklist khi gặp file lạ

```text
file → exiftool → strings | grep → xxd → binwalk → zsteg / steghide
```

- **Magic bytes:** đuôi file chỉ là nhãn, magic bytes mới cho biết loại file thật.
- **Metadata:** EXIF, chunk `tEXt` của PNG, comment của ZIP.
- **Dữ liệu nối thêm:** dữ liệu sau `IEND` (PNG) hoặc `FF D9` (JPEG).
- **Pixel:** LSB steganography.
- **Audio:** soi spectrogram toàn dải và dải tần thấp (50/60 Hz ENF).
- **Windows Registry:** tìm chuỗi UTF-16LE bằng `strings -el`, đọc khóa bằng `hivexsh`.
- **pcap:** Export Objects, Follow Stream, filter theo prefix của flag.
