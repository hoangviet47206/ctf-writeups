# Bắt gói tin

| | |
|---|---|
| **Nền tảng** | [LearningVN CTF](https://ctf.learningvn.com/challenges#B%E1%BA%AFt%20g%C3%B3i%20tin-132) |
| **Mảng** | Digital Forensics / Network Forensics |
| **File đề** | `capture.pcap` |
| **Công cụ** | Wireshark |
| **Định dạng flag** | `CODE_TOAN_BUG{...}` |

> File đề không được đính kèm trong repo. Bạn có thể tải trực tiếp tại link challenge ở trên.

## Phân tích

Mở `capture.pcap` bằng Wireshark thì file chỉ có **1 gói tin** dài 78 byte. Phần Packet Bytes hiện ngay nội dung dạng ASCII:

![Wireshark capture.pcap](images/01-wireshark-packet.png)

```text
GET /secret?flag=CODE_TOAN_BUG{packets_dont_lie} HTTP/1.1
Host: ctf.local
```

Đây là một HTTP request gửi flag qua tham số `flag` trên URL, ở dạng plaintext.

### Vì sao Wireshark hiện địa chỉ MAC lạ?

Cột Source/Destination hiện các địa chỉ MAC lạ (`65:63:72:65:74:3f`, `47:45:54:20:2f:73`) và Protocol là `0x666c`. Nguyên nhân là gói tin được ghi thẳng dữ liệu HTTP mà **không có header Ethernet/IP/TCP**. Wireshark vẫn cố đọc 14 byte đầu tiên như một header Ethernet, nên các byte ASCII bị hiểu nhầm thành địa chỉ MAC và EtherType:

| Trường Ethernet | Byte (hex) | ASCII |
|---|---|---|
| Destination MAC | `47 45 54 20 2f 73` | `GET /s` |
| Source MAC | `65 63 72 65 74 3f` | `ecret?` |
| EtherType | `66 6c` | `fl` |

Ghép lại vẫn là đầu của chuỗi `GET /secret?fl...`.

## Flag

```text
CODE_TOAN_BUG{packets_dont_lie}
```

## Bài học rút ra

- HTTP không mã hoá, nên dữ liệu trên URL (query string) hay trong body đều đọc được trực tiếp trong pcap.
- Khi Wireshark hiện địa chỉ hay protocol vô lý, hãy thử đọc chúng như ASCII. Rất có thể header đã bị thiếu hoặc bị làm giả.
- Có thể tìm nhanh bằng filter `frame contains "CODE"` hoặc chạy `strings capture.pcap`.
