# Shadow of the Intruder

| | |
|---|---|
| **Nền tảng** | [LearningVN CTF](https://ctf.learningvn.com/challenges#Shadow%20of%20the%20Intruder-54) |
| **Mảng** | Digital Forensics / Network Forensics |
| **File đề** | `network_company.pcap` |
| **Công cụ** | Wireshark |
| **Định dạng flag** | `CODE_TOAN_BUG{...}` |

> File đề không được đính kèm trong repo. Bạn có thể tải trực tiếp tại link challenge ở trên.

## Tóm tắt

Flag bị chia thành **3 mảnh** và giấu ở 3 chỗ khác nhau trong file pcap:

| Mảnh | Vị trí | Cách tìm |
|---|---|---|
| 1 | Payload TCP (stream 6, cổng SSH) | Display filter `tcp contains "CODE"` → Follow TCP Stream |
| 2 | File `part2.txt` tải qua HTTP | File → Export Objects → HTTP |
| 3 | Tên đối tượng HTTP trên `192.168.1.102:5000` | File → Export Objects → HTTP |

---

## Phân tích

### Mảnh 1: Tìm theo prefix của flag

Đã biết flag bắt đầu bằng `CODE`, cách nhanh nhất là tìm các gói tin có chứa chuỗi này ở dạng plaintext:

```text
tcp contains "CODE"
```

![Filter tcp contains CODE](images/01-tcp-contains-code.png)

Chỉ có một gói tin khớp là **packet 1643** (`127.0.0.1 → 127.0.0.1`). Wireshark nhận nó là SSH `Encrypted packet`, nhưng nếu chuỗi `CODE` khớp được thì rõ ràng dữ liệu này **không hề được mã hóa**.

Chuột phải → **Follow → TCP Stream** (`tcp.stream eq 6`):

![Follow TCP Stream](images/02-follow-tcp-stream.png)

Client gửi thẳng nội dung flag vào cổng SSH thay vì gửi banner SSH hợp lệ, nên server trả về `Invalid SSH identification string.`. Đây là mảnh đầu tiên:

```text
CODE_TOAN_BUG{ThE_HaacKED_
```

### Mảnh 2: File được truyền qua HTTP

Tiếp theo mình kiểm tra các file được truyền qua HTTP bằng **File → Export Objects → HTTP**:

![Export HTTP objects](images/03-export-http-objects.png)

Danh sách có file `part2.txt` (packet 3660 / 3674) từ `192.168.1.102`. Chọn file → **Save**, mở ra là có mảnh thứ hai:

```text
HoWDO_Y0U_FIND
```

### Mảnh 3: Tên đối tượng HTTP bất thường

Cũng trong danh sách đó, packet **3900** từ `192.168.1.102:5000` có tên file rất lạ:

```text
-THIS??$!241
```

Đây không phải tên file bình thường, mà chính là đường dẫn (URI) của request HTTP được dùng để giấu mảnh cuối của flag.

---

## Flag

Ghép 3 mảnh lại:

```text
CODE_TOAN_BUG{ThE_HaacKED_HoWDO_Y0U_FIND-THIS??$!241}
```

## Bài học rút ra

- Biết trước định dạng flag thì filter thẳng theo prefix: `frame contains "..."` / `tcp contains "..."`.
- Đừng tin hoàn toàn vào nhãn protocol của Wireshark. Wireshark gán nhãn theo **số cổng**, nên dữ liệu plaintext gửi vào cổng 22 vẫn bị hiện là "SSH Encrypted packet".
- **Export Objects (HTTP/SMB/FTP...)** là bước nên làm sớm với mọi file pcap. Ngoài nội dung file, hãy để ý cả **tên file/URI**, vì đó cũng có thể là nơi giấu dữ liệu.
