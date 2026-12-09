<div align="center">

# 🚩 CTF Writeups

**Writeup và ghi chú các bài CTF mình đã giải, tập trung vào Blue Team / DFIR và Web Security.**

![Writeups](https://img.shields.io/badge/writeups-13-blue?style=flat-square)
![Forensics](https://img.shields.io/badge/Digital%20Forensics-11-2ea44f?style=flat-square)
![Web](https://img.shields.io/badge/Web%20Exploitation-2-orange?style=flat-square)
![Malware](https://img.shields.io/badge/Malware%20Analysis-0-red?style=flat-square)
![Language](https://img.shields.io/badge/lang-Ti%E1%BA%BFng%20Vi%E1%BB%87t-yellow?style=flat-square)

</div>

---

## 📖 Giới thiệu

Repo này lưu lại quá trình mình học và luyện tập an toàn thông tin qua các bài CTF. Mỗi writeup không chỉ có flag, mà trình bày đầy đủ **cách tư duy**, **các bước phân tích**, **công cụ sử dụng** và **bài học rút ra**, để người đọc (và chính mình sau này) có thể áp dụng lại cho các bài tương tự.

## 📂 Cấu trúc repo

```text
ctf-writeups/
├── Digital-Forensics/        # Phân tích file, metadata, stego, network forensics
│   ├── CHEATSHEET.md         # Bảng tra cứu: Nhận diện -> Hướng đi & công cụ
│   └── <nền-tảng>/<ten-bai>/
├── Web-Exploitation/         # Lỗ hổng ứng dụng web
│   └── <nền-tảng>/<ten-bai>/
├── Malware-Analysis/         # Phân tích mã độc
│   └── <nền-tảng>/<ten-bai>/
├── TEMPLATE.md               # Khung chuẩn cho một writeup
└── README.md
```

Mỗi bài là một thư mục riêng:

```text
<ten-bai>/
├── README.md     # Writeup tổng hợp
├── images/       # Ảnh chụp màn hình minh hoạ các bước: 01-..., 02-...
├── dist/         # (tuỳ giải) File đề / thử thách
└── challenge/    # (tuỳ giải) Script giải và các file/ảnh sinh ra
```

## 🗂️ Danh mục

| Mảng | Mô tả | Số bài |
|---|---|:---:|
| 🔍 [Digital Forensics](Digital-Forensics/) | Magic bytes, metadata, steganography, audio, Windows Registry, phân tích pcap | 11 |
| 🌐 [Web Exploitation](Web-Exploitation/) | SQLi, XSS, SSTI, LFI, SSRF, IDOR, JWT... | 2 |
| 🦠 [Malware Analysis](Malware-Analysis/) | Phân tích tĩnh và phân tích động mã độc | 0 |

## 🏁 Writeups

### 🔍 Digital Forensics

> 📌 Cheatsheet tra cứu nhanh: [Nhận diện -> Hướng đi (Digital Forensics)](Digital-Forensics/CHEATSHEET.md)

<details open>
<summary><b>LearningVN CTF</b>: 8 bài</summary>

<br>

| # | Challenge | Chủ đề | Công cụ |
|:---:|---|---|---|
| 1 | [Chuỗi Ẩn](Digital-Forensics/CTFd/chuoi-an/) | Chuỗi hardcode trong binary | `strings` |
| 2 | [you can see me ??](Digital-Forensics/CTFd/you-can-see-me/) | Chuỗi hardcode trong ELF | `strings` |
| 3 | [Ảnh biết nói](Digital-Forensics/CTFd/anh-biet-noi/) | Metadata PNG (chunk `tEXt`) | `strings`, `exiftool` |
| 4 | [Đuôi thừa](Digital-Forensics/CTFd/duoi-thua/) | Dữ liệu nối sau `IEND` của PNG | `strings` |
| 5 | [Lời nhắn cuối file](Digital-Forensics/CTFd/loi-nhan-cuoi-file/) | ZIP comment | `unzip` |
| 6 | [whispers of the past](Digital-Forensics/CTFd/whispers-of-the-past/) | LSB steganography | `binwalk`, `zsteg` |
| 7 | [Bắt gói tin](Digital-Forensics/CTFd/bat-goi-tin/) | HTTP plaintext trong pcap | Wireshark |
| 8 | [Shadow of the Intruder](Digital-Forensics/CTFd/shadow-of-the-intruder/) | Network forensics, flag chia 3 mảnh | Wireshark |

</details>

<details open>
<summary><b>ImaginaryCTF 2025</b>: 3 bài</summary>

<br>

| # | Challenge | Chủ đề | Công cụ |
|:---:|---|---|---|
| 1 | [dinosaur](Digital-Forensics/ImaginaryCTF-2025/dinosaur/) | Text mosaic, Spectral Clustering & khôi phục QR | Python (`numpy`), `zbarimg` |
| 2 | [nightcore](Digital-Forensics/ImaginaryCTF-2025/nightcore/) | Audio forensics, phân tích tần số điện lưới (ENF) | `ffmpeg`, Python (`numpy`, `scipy`, `pandas`) |
| 3 | [obfuscated-1](Digital-Forensics/ImaginaryCTF-2025/obfuscated-1/) | Windows Registry (`NTUSER.DAT`), giải mã mật khẩu TightVNC | `strings`, `hivexsh`, `openssl` |

</details>

### 🌐 Web Exploitation

<details open>
<summary><b>ImaginaryCTF 2025</b>: 2 bài</summary>

<br>

| # | Challenge | Lỗ hổng | Công cụ |
|:---:|---|---|---|
| 1 | [codenames-1](Web-Exploitation/ImaginaryCTF-2025/codenames-1/) | Path Traversal / LFI qua `os.path.join()` | Firefox DevTools, Burp Suite, Python |
| 2 | [codenames-2](Web-Exploitation/ImaginaryCTF-2025/codenames-2/) | LFI kết hợp Stored XSS (Dotless JS) qua Selenium Bot | Firefox DevTools, Burp Suite |

</details>

### 🦠 Malware Analysis

*Đang cập nhật...*

## 🧰 Công cụ

| Mảng | Công cụ |
|---|---|
| **Forensics** | `file`, `strings`, `xxd`, `exiftool`, `binwalk`, `foremost`, `zsteg`, `steghide`, `zbarimg`, `hivexsh`, `ffmpeg`, `openssl`, Python |
| **Network** | Wireshark, `tshark`, `tcpdump` |
| **Web** | Burp Suite, `curl`, `ffuf`, `gobuster`, `sqlmap`, DevTools, Docker, Python |
| **Malware / RE** | Ghidra, `gdb`, `ltrace`, `strace` |
| **Môi trường** | Ubuntu (VirtualBox) |

## 📝 Bố cục một writeup

Mỗi writeup theo cùng một khung (xem [TEMPLATE.md](TEMPLATE.md)):

1. **Thông tin chung:** nền tảng, mảng, file đề, công cụ, định dạng flag
2. **Đề bài**
3. **Phân tích:** từng bước, kèm lệnh và ảnh minh hoạ
4. **Flag**
5. **Bài học rút ra**

## ⚠️ Lưu ý

- Với các giải lưu trữ đầy đủ (như **ImaginaryCTF 2025**), file đề được đặt trong `dist/`, còn script giải và kết quả sinh ra nằm trong `challenge/`. Các bài không đính kèm file đề đều có link tới challenge gốc.
- Writeup chứa **lời giải và flag**. Hãy tự thử sức trước khi đọc nhé.
- Nội dung chỉ phục vụ **mục đích học tập** trong môi trường CTF hợp pháp. Không áp dụng các kỹ thuật này lên hệ thống mà bạn không có quyền.

---

<div align="center">

⭐ Nếu repo hữu ích, hãy để lại một star nhé!

</div>
