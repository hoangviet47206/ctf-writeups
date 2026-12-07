# Chuỗi Ẩn

| | |
|---|---|
| **Nền tảng** | [LearningVN CTF](https://ctf.learningvn.com/challenges#Chu%E1%BB%97i%20%E1%BA%A9n-112) |
| **Mảng** | Digital Forensics |
| **File đề** | `chall` (file nhị phân) |
| **Công cụ** | `strings`, `grep` |
| **Định dạng flag** | `CODE_TOAN_BUG{...}` |

> File đề không được đính kèm trong repo. Bạn có thể tải trực tiếp tại link challenge ở trên.

## Đề bài

> File nhị phân này in ra 'nothing here', nhưng bên trong còn thứ khác. `strings` là bạn.

## Phân tích

Chạy thử thì chương trình chỉ in ra `nothing here`. Nhưng khi biên dịch, mọi chuỗi ký tự được khai báo trong code (kể cả những chuỗi không bao giờ được in ra) vẫn được lưu nguyên dạng plaintext trong file nhị phân, thường là ở section `.rodata`.

Lệnh `strings` sẽ trích ra tất cả các dãy ký tự in được (mặc định dài từ 4 ký tự trở lên) trong file. Kết hợp với `grep` để lọc theo prefix của flag:

```bash
strings chall | grep "CODE"
```

![strings chall | grep CODE](images/01-strings-grep.png)

## Flag

```text
CODE_TOAN_BUG{strings_will_find_me}
```

## Bài học rút ra

- Với mọi file lạ, nên làm theo thứ tự `file` → `strings | grep` → `xxd`. Rất nhiều bài forensics/reversing dễ có thể giải xong ngay ở bước `strings`.
- Chuỗi hardcode trong binary **không hề bị giấu**: chương trình không in ra không có nghĩa là chuỗi đó không nằm trong file.
- Nếu `strings` mặc định không ra kết quả, hãy thử `strings -e l` để tìm chuỗi UTF-16 little-endian (hay gặp trong file Windows).
