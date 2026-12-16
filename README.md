<div align="center">

# 🚩 CTF Writeups

**Writeup và ghi chú các bài CTF mình đã giải, sắp xếp theo từng giải đấu và các mảng đã làm.**

![Writeups](https://img.shields.io/badge/writeups-15-blue?style=flat-square)
![Forensics](https://img.shields.io/badge/Digital%20Forensics-11-2ea44f?style=flat-square)
![Web](https://img.shields.io/badge/Web%20Exploitation-2-orange?style=flat-square)
![Misc](https://img.shields.io/badge/Misc%20%2F%20OSINT-2-purple?style=flat-square)
![Malware](https://img.shields.io/badge/Malware%20Analysis-0-red?style=flat-square)
![Language](https://img.shields.io/badge/lang-Ti%E1%BA%BFng%20Vi%E1%BB%87t-yellow?style=flat-square)

</div>

---

## 📖 Giới thiệu

Repo này lưu lại quá trình mình học và luyện tập an toàn thông tin qua các bài CTF (tập trung vào Blue Team / DFIR và Web Security). Các bài được gom theo **từng giải đấu / nền tảng**, mở mỗi giải ra sẽ thấy rõ các mảng (`Digital-Forensics`, `Web-Exploitation`, `Malware-Analysis`...) mà mình đã giải trong giải đó.

## 📂 Cấu trúc repo

```text
ctf-writeups/
├── LA-CTF-2026/                  # Theo từng giải đấu / nền tảng
│   ├── README.md
│   └── Misc/
│       └── <ten-bai>/
├── ImaginaryCTF-2025/
│   ├── README.md                 # Tổng hợp các mảng đã làm trong giải
│   ├── Digital-Forensics/
│   │   └── <ten-bai>/
│   └── Web-Exploitation/
│       └── <ten-bai>/
├── LearningVN-CTF/
│   ├── README.md
│   └── Digital-Forensics/
│       └── <ten-bai>/
├── Cheatsheets/                  # Bảng tra cứu nhanh theo mảng
│   └── digital-forensics.md
├── TEMPLATE.md                   # Khung chuẩn cho một writeup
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

## 🗂️ Tổng quan theo giải

| Giải đấu / Nền tảng | Các mảng đã làm | Số bài |
|---|---|:---:|
| 🏆 [LA CTF 2026](LA-CTF-2026/) | Misc / OSINT (2) | 2 |
| 🏆 [ImaginaryCTF 2025](ImaginaryCTF-2025/) | Digital Forensics (3), Web Exploitation (2) | 5 |
| 🎯 [LearningVN CTF](LearningVN-CTF/) | Digital Forensics (8) | 8 |

## 📌 Cheatsheets

- 🔍 [Digital Forensics Cheatsheet (Nhận diện -> Hướng đi)](Cheatsheets/digital-forensics.md)

## 🏁 Writeups

### 🏆 [LA CTF 2026](LA-CTF-2026/)

<details open>
<summary><b>🧩 Misc / OSINT</b>: 2 bài</summary>

<br>

| # | Challenge | Chủ đề | Công cụ |
|:---:|---|---|---|
| 1 | [cat bomb!](LA-CTF-2026/Misc/cat-bomb/) | OSINT / Geolocation trên Google Street View | `exiftool`, Google Maps / Street View |
| 2 | [grammar](LA-CTF-2026/Misc/grammar/) | Context-Free Grammar (EBNF) & khôi phục Parse Tree | Phân tích thủ công |

</details>

### 🏆 [ImaginaryCTF 2025](ImaginaryCTF-2025/)

<details open>
<summary><b>🔍 Digital Forensics</b>: 3 bài</summary>

<br>

| # | Challenge | Chủ đề | Công cụ |
|:---:|---|---|---|
| 1 | [dinosaur](ImaginaryCTF-2025/Digital-Forensics/dinosaur/) | Text mosaic, Spectral Clustering & khôi phục QR | Python (`numpy`), `zbarimg` |
| 2 | [nightcore](ImaginaryCTF-2025/Digital-Forensics/nightcore/) | Audio forensics, phân tích tần số điện lưới (ENF) | `ffmpeg`, Python (`numpy`, `scipy`, `pandas`) |
| 3 | [obfuscated-1](ImaginaryCTF-2025/Digital-Forensics/obfuscated-1/) | Windows Registry (`NTUSER.DAT`), giải mã mật khẩu TightVNC | `strings`, `hivexsh`, `openssl` |

</details>

<details open>
<summary><b>🌐 Web Exploitation</b>: 2 bài</summary>

<br>

| # | Challenge | Lỗ hổng | Công cụ |
|:---:|---|---|---|
| 1 | [codenames-1](ImaginaryCTF-2025/Web-Exploitation/codenames-1/) | Path Traversal / LFI qua `os.path.join()` | Firefox DevTools, Burp Suite, Python |
| 2 | [codenames-2](ImaginaryCTF-2025/Web-Exploitation/codenames-2/) | LFI kết hợp Stored XSS (Dotless JS) qua Selenium Bot | Firefox DevTools, Burp Suite |

</details>

### 🎯 [LearningVN CTF](LearningVN-CTF/)

<details open>
<summary><b>🔍 Digital Forensics</b>: 8 bài</summary>

<br>

| # | Challenge | Chủ đề | Công cụ |
|:---:|---|---|---|
| 1 | [Chuỗi Ẩn](LearningVN-CTF/Digital-Forensics/chuoi-an/) | Chuỗi hardcode trong binary | `strings` |
| 2 | [you can see me ??](LearningVN-CTF/Digital-Forensics/you-can-see-me/) | Chuỗi hardcode trong ELF | `strings` |
| 3 | [Ảnh biết nói](LearningVN-CTF/Digital-Forensics/anh-biet-noi/) | Metadata PNG (chunk `tEXt`) | `strings`, `exiftool` |
| 4 | [Đuôi thừa](LearningVN-CTF/Digital-Forensics/duoi-thua/) | Dữ liệu nối sau `IEND` của PNG | `strings` |
| 5 | [Lời nhắn cuối file](LearningVN-CTF/Digital-Forensics/loi-nhan-cuoi-file/) | ZIP comment | `unzip` |
| 6 | [whispers of the past](LearningVN-CTF/Digital-Forensics/whispers-of-the-past/) | LSB steganography | `binwalk`, `zsteg` |
| 7 | [Bắt gói tin](LearningVN-CTF/Digital-Forensics/bat-goi-tin/) | HTTP plaintext trong pcap | Wireshark |
| 8 | [Shadow of the Intruder](LearningVN-CTF/Digital-Forensics/shadow-of-the-intruder/) | Network forensics, flag chia 3 mảnh | Wireshark |

</details>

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
