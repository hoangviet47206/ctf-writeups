# CTF Writeups

Tổng hợp writeup các bài CTF mình đã giải, tập trung vào mảng **Blue Team / DFIR**.

> File đề không được đính kèm. Mỗi writeup đều có link tới challenge gốc.

## Digital Forensics

### [LearningVN CTF](https://ctf.learningvn.com/challenges)

| Challenge | Chủ đề | Công cụ |
|---|---|---|
| [Chuỗi Ẩn](Digital-Forensics/CTFd/chuoi-an/) | Chuỗi hardcode trong binary | `strings` |
| [you can see me ??](Digital-Forensics/CTFd/you-can-see-me/) | Chuỗi hardcode trong ELF | `strings` |
| [Ảnh biết nói](Digital-Forensics/CTFd/anh-biet-noi/) | Metadata PNG (chunk `tEXt`) | `strings`, `exiftool` |
| [Đuôi thừa](Digital-Forensics/CTFd/duoi-thua/) | Dữ liệu nối sau `IEND` của PNG | `strings` |
| [Lời nhắn cuối file](Digital-Forensics/CTFd/loi-nhan-cuoi-file/) | ZIP comment | `unzip` |
| [whispers of the past](Digital-Forensics/CTFd/whispers-of-the-past/) | LSB steganography | `binwalk`, `zsteg` |
| [Bắt gói tin](Digital-Forensics/CTFd/bat-goi-tin/) | HTTP plaintext trong pcap | Wireshark |
| [Shadow of the Intruder](Digital-Forensics/CTFd/shadow-of-the-intruder/) | Network forensics, flag chia 3 mảnh | Wireshark |

## Malware Analysis

*Đang cập nhật...*
