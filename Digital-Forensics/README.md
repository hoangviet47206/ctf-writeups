# Digital Forensics

Writeup các bài CTF mảng **Digital Forensics**: phân tích file, metadata, steganography và network forensics.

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

## Checklist khi gặp file lạ

```text
file → exiftool → strings | grep → xxd → binwalk → zsteg / steghide
```

- **Magic bytes:** đuôi file chỉ là nhãn, magic bytes mới cho biết loại file thật.
- **Metadata:** EXIF, chunk `tEXt` của PNG, comment của ZIP.
- **Dữ liệu nối thêm:** dữ liệu sau `IEND` (PNG) hoặc `FF D9` (JPEG).
- **Pixel:** LSB steganography.
- **pcap:** Export Objects, Follow Stream, filter theo prefix của flag.
