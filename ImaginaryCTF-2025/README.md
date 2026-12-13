# ImaginaryCTF 2025

Writeup các bài mình đã giải trong [ImaginaryCTF 2025](https://github.com/ImaginaryCTF/ImaginaryCTF-2025-Challenges), chia theo từng mảng đã làm.

## Digital Forensics (3 bài)

| # | Challenge | Chủ đề | Công cụ |
|:---:|---|---|---|
| 1 | [dinosaur](Digital-Forensics/dinosaur/) | Text mosaic, Spectral Clustering & khôi phục QR | Python (`numpy`), `zbarimg` |
| 2 | [nightcore](Digital-Forensics/nightcore/) | Audio forensics, phân tích tần số điện lưới (ENF) | `ffmpeg`, Python (`numpy`, `scipy`, `pandas`) |
| 3 | [obfuscated-1](Digital-Forensics/obfuscated-1/) | Windows Registry (`NTUSER.DAT`), giải mã mật khẩu TightVNC | `strings`, `hivexsh`, `openssl` |

## Web Exploitation (2 bài)

| # | Challenge | Lỗ hổng | Công cụ |
|:---:|---|---|---|
| 1 | [codenames-1](Web-Exploitation/codenames-1/) | Path Traversal / LFI qua `os.path.join()` | Firefox DevTools, Burp Suite, Python |
| 2 | [codenames-2](Web-Exploitation/codenames-2/) | LFI kết hợp Stored XSS (Dotless JS) qua Selenium Bot | Firefox DevTools, Burp Suite |
