# obfuscated-1

| | |
|---|---|
| **Nền tảng** | [ImaginaryCTF 2025](https://github.com/ImaginaryCTF/ImaginaryCTF-2025-Challenges/tree/main/Forensics/obfuscated-1) |
| **Mảng** | Digital Forensics |
| **File đề** | [`dist/Users.zip`](dist/Users.zip) |
| **Công cụ** | `unzip`, `grep`, `strings`, `hivexsh`, `xxd`, `openssl` |
| **Định dạng flag** | `ictf{...}` |

## Đề bài

> I installed every old software known to man... The flag is the VNC password, wrapped in ictf{}.

## Phân tích

### Bước 1: Xác định phần mềm VNC được cài trên máy

Đề yêu cầu tìm mật khẩu VNC của máy. Trên Windows, cấu hình và mật khẩu VNC theo từng user thường được lưu trong `AppData` hoặc trong file registry cá nhân `NTUSER.DAT`.

Giải nén [`dist/Users.zip`](dist/Users.zip) ta thu được thư mục người dùng `Users/rumi/` gồm `AppData`, `NTUSER.DAT` và các thư mục mặc định của Windows. Khi thử `grep` từ khóa `vnc` trên toàn bộ thư mục `rumi`, kết quả trả về rất nhiều dòng rác từ bộ chỉ mục tìm kiếm (Windows Search), nhưng nhìn vào nội dung có thể thấy ngay tên phần mềm là **TightVNC Server**:

![Tìm từ khóa VNC trong thư mục user rumi](images/01-grep-vnc.png)

Để kiểm tra chắc chắn hơn trong Registry, mình dùng `strings -el` (đọc chuỗi UTF-16LE của Windows) trên file `NTUSER.DAT`:

```bash
strings -el NTUSER.DAT | grep -i vnc
```

Kết quả hiện ra hàng loạt đường dẫn tới `C:\Program Files\TightVNC\tvnserver.exe` cùng các shortcut cấu hình TightVNC Server. Như vậy cấu hình của nó sẽ nằm ở nhánh Registry quen thuộc là `Software\TightVNC\Server`.

### Bước 2: Đọc khóa `Password` trong `NTUSER.DAT`

Mình dùng `hivexsh` để mở trực tiếp file binary registry hive `NTUSER.DAT` ngay trên Linux:

```bash
hivexsh NTUSER.DAT
```

Chuyển vào nhánh `Software\TightVNC\Server` và liệt kê các giá trị bằng `lsval`:

```text
NTUSER.DAT\> cd Software\TightVNC\Server
NTUSER.DAT\Software\TightVNC\Server> lsval
...
"AcceptRfbConnections"=dword:00000001
"UseVncAuthentication"=dword:00000001
...
"Password"=hex(3):7e,9b,31,12,48,b7,c8,a8
```

Ta lấy được mật khẩu đã mã hoá gồm 8 byte hex: `7e9b311248b7c8a8`.

### Bước 3: Giải mã mật khẩu TightVNC

Các phần mềm họ VNC cổ điển (TightVNC, RealVNC, UltraVNC...) đều không băm mật khẩu mà mã hoá bằng **DES-ECB** với khóa 8 byte cố định `23 52 6b 06 23 4e 58 07`. Điểm đặc thù của VNC là thứ tự bit trong mỗi byte của khóa này bị đảo ngược (bit-mirrored), tạo thành khóa thực tế khi đưa vào chuẩn DES là **`e84ad660c4721ae0`**.

Chuyển chuỗi hex sang byte thô bằng `xxd` rồi giải mã trực tiếp qua `openssl` (với OpenSSL 3 cần thêm `-provider legacy` để bật thuật toán DES cũ):

```bash
echo -n "7e9b311248b7c8a8" | xxd -r -p | openssl enc -des-ecb -d -nopad -K e84ad660c4721ae0 -provider legacy -provider default && echo
```

Lệnh trả về chuỗi `Slay4U!!`, bọc lại theo định dạng của giải là ra flag.

## Flag

```text
ictf{Slay4U!!}
```

## Bài học rút ra

- Khi phân tích profile người dùng Windows trên Linux, chạy `strings -el NTUSER.DAT | grep -i <từ_khóa>` là cách rất nhanh để xác định phần mềm mục tiêu (lưu ý cờ `-el` vì chuỗi Windows Registry dùng UTF-16LE), sau đó dùng `hivexsh` để đọc đúng nhánh cần tìm.
- Mật khẩu của hầu hết các bản VNC truyền thống lưu trong Registry đều dùng chung khóa DES cố định `e84ad660c4721ae0`, có thể giải mã ngược bằng một dòng `openssl` mà không cần brute-force.
