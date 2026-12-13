# Digital Forensics Cheatsheet (Nhận diện -> Hướng đi)

Tài liệu tra cứu nhanh khi làm bài CTF mảng **Digital Forensics / DFIR**: nhìn dấu hiệu của file đề hoặc gợi ý trong mô tả để chọn đúng hướng kiểm tra và công cụ tương ứng.

---

## 1. Quy trình 60 giây đầu tiên với mọi file lạ

Trước khi đoán hướng phức tạp, chạy một lượt các lệnh cơ bản để không bỏ sót flag giấu kiểu đơn giản:

```bash
file <file>                                             # Kiểm tra loại file thật theo magic bytes
exiftool <file>                                         # Xem toàn bộ metadata
strings <file> | grep -iE "flag|ictf|ctf|code"          # Tìm chuỗi ASCII theo prefix flag
strings -el <file> | grep -iE "flag|ictf|ctf|code"      # Tìm chuỗi UTF-16LE (hay gặp trên file Windows)
binwalk <file>                                          # Kiểm tra có file khác ghép/nhúng bên trong không
xxd <file> | head -n 20 && xxd <file> | tail -n 20      # Soi header và phần đuôi cuối file
```

### Bảng Magic Bytes thường gặp

| Định dạng | Hex đầu file | ASCII / Ghi chú |
|---|---|---|
| PNG | `89 50 4E 47 0D 0A 1A 0A` | `.PNG....` (kết thúc bằng chunk `IEND`) |
| JPEG | `FF D8 FF` | Kết thúc bằng `FF D9` |
| GIF | `47 49 46 38 37 61` / `39 61` | `GIF87a` / `GIF89a` |
| ZIP / Office / APK / JAR | `50 4B 03 04` | `PK..` (`.docx`, `.xlsx`, `.pptx` đều là ZIP) |
| GZIP | `1F 8B 08` | Nén `gzip` |
| PDF | `25 50 44 46` | `%PDF` |
| ELF (Linux binary) | `7F 45 4C 46` | `.ELF` |
| PE (Windows `.exe`/`.dll`) | `4D 5A` | `MZ` |
| PCAP / PCAPNG | `D4 C3 B2 A1` / `0A 0D 0D 0A` | File bắt gói tin mạng |
| SQLite 3 | `53 51 4C 69 74 65 20 66 6F 72 6D 61 74 20 33` | `SQLite format 3` (History trình duyệt, DB app) |
| Windows Registry Hive | `72 65 67 66` | `regf` (`NTUSER.DAT`, `SAM`, `SYSTEM`, `SOFTWARE`) |

---

## 2. Bảng phản xạ: Nhận diện -> Hướng đi

### A. File tổng quát, Binary & Text lạ

| Dấu hiệu nhận diện | Hướng đi & Công cụ | Ví dụ trong repo |
|---|---|---|
| File không có đuôi hoặc mở báo lỗi corrupt | Soi `xxd <file> \| head` đối chiếu bảng Magic Bytes. File có thể bị sửa vài byte đầu, bị XOR một khóa 1 byte, hoặc bị đảo ngược toàn bộ byte. Với PNG dùng `pngcheck -v` để biết chính xác chunk nào hỏng. | |
| File thực thi (ELF / `.exe`) chạy chỉ in ra một câu vô thưởng vô phạt | Quét chuỗi tĩnh trong `.rodata` bằng `strings` và `strings -el`. Nếu không thấy, mở bằng Ghidra xem hàm `main` có ghép từng ký tự hoặc XOR mảng byte không. | [Chuỗi Ẩn](../LearningVN-CTF/Digital-Forensics/chuoi-an/), [you can see me ??](../LearningVN-CTF/Digital-Forensics/you-can-see-me/) |
| File mở bình thường nhưng dung lượng hơi lớn, hoặc đề nhắc "đuôi", "phần thừa" | Kiểm tra dữ liệu nằm sau điểm kết thúc hợp lệ (`IEND` với PNG, `FF D9` với JPEG) bằng `xxd <file> \| tail` hoặc `strings`. Nếu phần nối thêm là file nhị phân thì tách bằng `binwalk -e` hoặc `foremost`. | [Đuôi thừa](../LearningVN-CTF/Digital-Forensics/duoi-thua/) |
| File text chứa hàng chục nghìn từ / ký tự / tên emoji lặp đi lặp lại | Đếm tổng số từ hoặc ký tự (`wc -w`, `wc -c`). Nếu ra **số chính phương** hoặc tách được thành tích `W * H` hợp lý -> dữ liệu biểu diễn **lưới ảnh 2D** (mosaic). Ánh xạ mỗi token sang một màu (hoặc dùng Spectral Clustering theo tần suất đứng cạnh nhau nếu không biết màu gốc) để dựng lại ảnh. | [dinosaur](../ImaginaryCTF-2025/Digital-Forensics/dinosaur/) |
| Ảnh mã QR dựng lại bị mờ, nhiễu, thiếu góc hoặc quét không ăn | 1. Kiểm tra xem QR có bị **đảo màu** (ô trắng trên nền đen) không -> đảo lại thành ô đen nền trắng và chừa viền trắng (quiet zone).<br>2. Dùng ngưỡng thích nghi (Adaptive Thresholding) và vẽ đè lại các mẫu cố định của chuẩn QR (3 ô Finder `7x7` ở góc, đường Timing hàng/cột 6, ô Alignment) rồi quét bằng `zbarimg`. | [dinosaur](../ImaginaryCTF-2025/Digital-Forensics/dinosaur/) |

### B. Ảnh (Image Steganography)

| Dấu hiệu nhận diện | Hướng đi & Công cụ | Ví dụ trong repo |
|---|---|---|
| Đề gợi ý "ảnh biết nói", "tác giả", "ghi chú", "vị trí chụp" | Đọc toàn bộ EXIF, tọa độ GPS và các chunk văn bản (`tEXt`, `zTXt`, `iTXt`) bằng `exiftool`, `pngcheck -t`, hoặc `strings`. | [Ảnh biết nói](../LearningVN-CTF/Digital-Forensics/anh-biet-noi/) |
| Ảnh PNG nhìn bị lùn bất thường / cụt mất phần dưới, hoặc báo sai CRC ở `IHDR` | Chiều cao (Height) trong chunk `IHDR` đã bị sửa nhỏ lại để che phần dưới bức ảnh (hay gặp trong ảnh chụp màn hình bị crop bằng tool lỗi hoặc bài CTF sửa hex). Sửa tăng giá trị Height ở offset `0x14 - 0x17` (hoặc viết script khớp lại CRC32 của `IHDR`). | |
| Ảnh PNG / BMP sạch metadata và `binwalk`, nhìn mắt thường bình thường | Khả năng cao giấu tin ở các bit thấp của pixel (**LSB**). Chạy `zsteg -a <file.png>` để quét tự động mọi tổ hợp kênh màu (nếu chuỗi đọc được bị lật ngược thì `\| rev`). Ngoài ra mở `stegsolve` để lật xem từng bit plane R/G/B/A (có thể giấu ảnh QR ở bit 0). | [whispers of the past](../LearningVN-CTF/Digital-Forensics/whispers-of-the-past/) |
| Ảnh JPEG sạch metadata và `binwalk` | `zsteg` không dùng cho JPEG. Thay bằng `steghide info <file.jpg>` / `steghide extract -sf <file.jpg>` (thử bấm Enter với mật khẩu rỗng trước, sau đó thử các chuỗi tìm được quanh đề bài; nếu cần crack bằng wordlist thì dùng `stegseek <file.jpg> rockyou.txt`). | |
| Ảnh động GIF | Tách toàn bộ các frame ra ảnh lẻ (`ffmpeg -i a.gif frame_%03d.png`) để xem có frame nào chớp nhanh chứa flag không. Kiểm tra cả khoảng thời gian trễ (delay time) giữa từng frame bằng `exiftool` vì dãy delay (ví dụ `10ms` và `50ms`) có thể mã hoá nhị phân `0/1` hoặc mã Morse. | |

### C. File nén & Tài liệu (Archive / Office / PDF)

| Dấu hiệu nhận diện | Hướng đi & Công cụ | Ví dụ trong repo |
|---|---|---|
| File ZIP giải nén ra file rỗng hoặc vô nghĩa, đề nhắc "lời nhắn cuối" | Kiểm tra trường **ZIP comment** bằng `unzip -z <file.zip>` hoặc `exiftool`. | [Lời nhắn cuối file](../LearningVN-CTF/Digital-Forensics/loi-nhan-cuoi-file/) |
| File ZIP đòi mật khẩu | 1. Mở hex kiểm tra **giả mã hoá (fake encryption)**: nếu cờ mã hoá ở Local File Header là `00 00` nhưng ở Central Directory là `09 00` thì sửa về `00 00` là giải nén được ngay.<br>2. Kiểm tra phương thức mã hoá (`7z l -slt`): nếu là `ZipCrypto` cũ và mình biết trước một file bên trong (hoặc biết header PNG/PDF...) -> tấn công **Known-Plaintext** bằng `bkcrack`.<br>3. Nếu không có plaintext -> chạy `zip2john` + `john --wordlist=rockyou.txt`. | |
| File `.docx`, `.xlsx`, `.pptx` | Đổi đuôi hoặc giải nén thẳng bằng `unzip file.docx -d extracted/`. Kiểm tra ảnh/file nhúng trong `media/`, chữ ẩn trong XML, comment, và macro VBA độc hại bằng `olevba`. | |
| File `.pdf` có đoạn bị bôi đen hoặc trắng trơn | Thử `pdftotext file.pdf -` (nhiều bài chỉ vẽ hình chữ nhật đen đè lên chữ chứ không xoá text), `pdfimages -all file.pdf out` để trích ảnh gốc, hoặc dùng `pdf-parser.py` / `qpdf --qdf` để đọc các object stream ẩn. | |

### D. Âm thanh (Audio Forensics)

| Dấu hiệu nhận diện | Hướng đi & Công cụ | Ví dụ trong repo |
|---|---|---|
| Nghe có tiếng rè, tiếng rít điện tử hoặc khoảng lặng bất thường | Mở bằng **Audacity** hoặc **Sonic Visualiser**, chuyển chế độ hiển thị từ Waveform sang **Spectrogram** (chỉnh dải tần lên tối đa và thử đổi thang Linear / Logarithmic) để tìm chữ hoặc mã QR vẽ trên phổ âm. | |
| Tiếng tít - tè ngắt quãng hoặc tiếng bấm số điện thoại | Mã Morse (có thể thả vào Morse decoder hoặc nhìn trực tiếp trên Waveform) hoặc âm bấm phím **DTMF** (giải mã bằng `multimon-ng -a DTMF`). | |
| Bản nhạc `.wav` nghe hoàn toàn tự nhiên, không rè | Audio **LSB Steganography**: đọc bit cuối cùng của từng mẫu biên độ PCM bằng Python (`scipy.io.wavfile`) hoặc dùng công cụ `stegolsb wavsteg` / `deepsound` (nếu có gợi ý mật khẩu). | |
| Đề nhắc tới `50Hz` / `60Hz mains` (điện lưới) và hỏi **timestamp ghi âm** | **ENF Analysis (Electric Network Frequency)**: đổi sang WAV bằng `ffmpeg`, vẽ spectrogram thu hẹp ở vùng tần số thấp (`40 - 100 Hz`) để xác nhận vạch ù nền, sau đó chạy **FFT** trên toàn đoạn tìm đỉnh chính xác quanh `50/60 Hz` rồi đối chiếu (nội suy) với file dữ liệu lịch sử điện lưới. | [nightcore](../ImaginaryCTF-2025/Digital-Forensics/nightcore/) |
| Bản nhạc stereo nghe hơi lệch pha hoặc có 2 kênh giống hệt nhau | Tách 2 kênh Left và Right trong Audacity, đảo pha (Invert) một kênh rồi trộn lại thành Mono: phần nhạc giống nhau ở 2 kênh sẽ tự triệt tiêu, để lộ thông điệp ẩn. | |

### E. Phân tích gói tin mạng (Network Forensics - PCAP)

| Dấu hiệu nhận diện | Hướng đi & Công cụ | Ví dụ trong repo |
|---|---|---|
| Mới mở pcap và đã biết trước prefix của flag | Lọc thẳng dữ liệu không mã hoá bằng display filter: `frame contains "ictf"` hoặc `tcp contains "CODE"`. | [Bắt gói tin](../LearningVN-CTF/Digital-Forensics/bat-goi-tin/), [Shadow of the Intruder](../LearningVN-CTF/Digital-Forensics/shadow-of-the-intruder/) |
| File pcap lớn, nhiều gói tin chưa rõ tập trung ở đâu | Mở **Statistics -> Protocol Hierarchy** để xem có những giao thức gì (HTTP, FTP, SMB, DNS, ICMP, TLS, USB...) và **Statistics -> Conversations** để tìm cặp IP truyền nhiều dữ liệu nhất. | |
| Có lưu lượng truyền file qua HTTP / SMB / FTP / TFTP | Vào **File -> Export Objects -> HTTP (hoặc SMB/TFTP...)** để lưu toàn bộ file ra kiểm tra. Nhớ đọc kỹ cả cột **Filename / URI** trên bảng này vì mảnh flag có thể nằm ngay ở đường dẫn request. | [Shadow of the Intruder](../LearningVN-CTF/Digital-Forensics/shadow-of-the-intruder/) |
| Wireshark hiện địa chỉ MAC/Protocol vô lý, hoặc báo `Encrypted packet` trên cổng 22/443 nhưng gói rất ngắn | Đừng tin hoàn toàn nhãn giao thức của Wireshark: nó gán nhãn theo số cổng, hoặc gói tin bị ghi thiếu header Ethernet/IP nên byte chữ bị đọc nhầm thành địa chỉ MAC. Hãy nhìn thẳng khung **ASCII** ở Packet Bytes và chuột phải **Follow -> TCP/UDP Stream**. | [Bắt gói tin](../LearningVN-CTF/Digital-Forensics/bat-goi-tin/), [Shadow of the Intruder](../LearningVN-CTF/Digital-Forensics/shadow-of-the-intruder/) |
| Hàng loạt truy vấn DNS tới cùng một tên miền có subdomain dài dạng hex/base64, hoặc gói ping ICMP liên tiếp | Dữ liệu bị tuồn ra ngoài (**DNS / ICMP Exfiltration**). Dùng `tshark` trích riêng trường subdomain hoặc `icmp.data` theo đúng thứ tự, lọc bỏ gói trùng lặp rồi giải mã hex/base64. | |
| File pcap chứa giao thức **USB** (`URB_INTERRUPT in`) | Thường là bài bắt phím gõ (**USB Keyboard** - payload 8 byte HID) hoặc di chuyển chuột vẽ chữ (**USB Mouse** - payload 4 đến 8 byte chứa `dx, dy` và nút bấm). Dùng `tshark` xuất cột `usbhid.data` / `usb.capdata` rồi chạy script map keycode hoặc vẽ toạ độ chuột bằng `matplotlib`. | |
| Lưu lượng HTTPS / TLS không đọc được nội dung | Tìm xem trong đề hoặc trong các luồng FTP/HTTP/SMB trước đó có bị lộ file khóa phiên **`SSLKEYLOGFILE`** hoặc private key `.pem`/`.key` của server không -> nạp vào Wireshark tại *Edit -> Preferences -> Protocols -> TLS*. | |

### F. Windows Forensics, Disk & Memory (DFIR)

| Dấu hiệu nhận diện | Hướng đi & Công cụ | Ví dụ trong repo |
|---|---|---|
| Cho thư mục `Users/<tên_user>` hoặc các file `NTUSER.DAT`, `SAM`, `SYSTEM`, `SOFTWARE` | Phân tích **Windows Registry**: chạy `strings -el NTUSER.DAT \| grep -i <từ_khóa>` để tìm nhanh dấu vết phần mềm đã cài/chạy, sau đó mở trực tiếp hive bằng `hivexsh` (trên Linux) hoặc **Registry Explorer** (trên Windows) để đọc khóa cấu hình, `Run` keys, `UserAssist`, `RecentDocs`. | [obfuscated-1](../ImaginaryCTF-2025/Digital-Forensics/obfuscated-1/) |
| Lấy được chuỗi mật khẩu đã mã hoá của phần mềm cũ (VNC, WinSCP, FileZilla, mRemoteNG...) trong Registry hoặc `AppData` | Không đi brute-force ngay: hãy tra xem phần mềm đó có dùng **khóa đối xứng cố định** hoặc thuật toán làm rối có thể đảo ngược không. Ví dụ họ VNC (TightVNC/RealVNC) luôn dùng DES-ECB với khóa mặc định `e84ad660c4721ae0`. | [obfuscated-1](../ImaginaryCTF-2025/Digital-Forensics/obfuscated-1/) |
| Cho thư mục `AppData` của người dùng Windows | Kiểm tra lịch sử/cookie trình duyệt (`AppData\Local\Google\Chrome\User Data\Default\History`, Firefox `places.sqlite` -> mở bằng `sqlite3`), lịch sử lệnh PowerShell (`AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt`), và file `.lnk` trong `Recent`. | |
| Cho thư mục log `.evtx` (`Security.evtx`, `System.evtx`, PowerShell, Sysmon) | Dùng **Chainsaw**, **Hayabusa**, `evtx_dump` hoặc Event Viewer. Tập trung các Event ID quan trọng:<br>- `4624` / `4625`: Đăng nhập thành công / thất bại<br>- `4688` / Sysmon `1`: Tạo tiến trình mới (kèm command line)<br>- `4104`: PowerShell Script Block Logging (hay chứa nguyên đoạn script mã độc/flag)<br>- `7045`: Cài đặt Service mới<br>- Sysmon `3` (kết nối mạng), `11` (tạo file), `22` (truy vấn DNS). | |
| File ảnh đĩa (`.img`, `.dd`, `.raw`, `.E01`, `.vhd`) | Dùng **FTK Imager** / **Autopsy** hoặc bộ **The Sleuth Kit** trên Linux:<br>- `mmls disk.img`: xem bảng phân vùng và sector bắt đầu<br>- `fls -o <offset> -r -p disk.img`: liệt kê toàn bộ cây thư mục kể cả **file đã xoá**<br>- `icat -o <offset> disk.img <inode> > out`: trích xuất file theo số inode. | |
| File dump bộ nhớ RAM (`.mem`, `.raw`, `.dmp`, `.vmem`) | Dùng **Volatility 3** (`vol -f mem.raw <plugin>`):<br>1. `windows.info` -> xác định hệ điều hành<br>2. `windows.pstree` / `windows.cmdline` -> tìm tiến trình lạ (`cmd.exe`, `powershell.exe`, `notepad.exe`, file ở `Temp`/`Downloads`)<br>3. `windows.netscan` -> xem kết nối C2 / cổng đang mở<br>4. `windows.filescan \| grep -iE "flag\|secret\|desktop"` rồi trích file ra bằng `windows.dumpfiles`. | |

---

## 3. Các lệnh ngắn hay dùng lại

```bash
# Trích nhanh một trường cụ thể từ file pcap bằng tshark (ví dụ DNS query hoặc USB data)
tshark -r capture.pcap -Y "dns.flags.response == 0" -T fields -e dns.qry.name
tshark -r usb.pcap -Y "usbhid.data" -T fields -e usbhid.data

# Đổi âm thanh sang WAV chuẩn PCM để đọc bằng scipy trong Python
ffmpeg -i input.mp3 output.wav

# Mở và đọc giá trị trong Windows Registry hive trên Linux
hivexsh NTUSER.DAT
# (trong shell): cd Software\TightVNC\Server -> ls -> lsval

# Giải mã mật khẩu VNC 8 byte hex (khóa DES mặc định e84ad660c4721ae0)
echo -n "<16_ky_tu_hex>" | xxd -r -p | openssl enc -des-ecb -d -nopad -K e84ad660c4721ae0 -provider legacy -provider default && echo

# Crack nhanh mật khẩu steghide trên ảnh JPG
stegseek image.jpg /usr/share/wordlists/rockyou.txt
```
