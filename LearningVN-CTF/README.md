# LearningVN CTF

Writeup các bài luyện tập trên nền tảng [LearningVN CTF](https://ctf.learningvn.com/challenges).

## Digital Forensics (8 bài)

| # | Challenge | Chủ đề | Công cụ |
|:---:|---|---|---|
| 1 | [Chuỗi Ẩn](Digital-Forensics/chuoi-an/) | Chuỗi hardcode trong binary | `strings` |
| 2 | [you can see me ??](Digital-Forensics/you-can-see-me/) | Chuỗi hardcode trong ELF | `strings` |
| 3 | [Ảnh biết nói](Digital-Forensics/anh-biet-noi/) | Metadata PNG (chunk `tEXt`) | `strings`, `exiftool` |
| 4 | [Đuôi thừa](Digital-Forensics/duoi-thua/) | Dữ liệu nối sau `IEND` của PNG | `strings` |
| 5 | [Lời nhắn cuối file](Digital-Forensics/loi-nhan-cuoi-file/) | ZIP comment | `unzip` |
| 6 | [whispers of the past](Digital-Forensics/whispers-of-the-past/) | LSB steganography | `binwalk`, `zsteg` |
| 7 | [Bắt gói tin](Digital-Forensics/bat-goi-tin/) | HTTP plaintext trong pcap | Wireshark |
| 8 | [Shadow of the Intruder](Digital-Forensics/shadow-of-the-intruder/) | Network forensics, flag chia 3 mảnh | Wireshark |
