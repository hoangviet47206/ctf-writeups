# Lời nhắn cuối file

| | |
|---|---|
| **Nền tảng** | [LearningVN CTF](https://ctf.learningvn.com/challenges#L%E1%BB%9Di%20nh%E1%BA%AFn%20cu%E1%BB%91i%20file-115) |
| **Mảng** | Digital Forensics |
| **File đề** | `archive.zip` |
| **Công cụ** | `unzip` |
| **Định dạng flag** | `CODE_TOAN_BUG{...}` |

> File đề không được đính kèm trong repo. Bạn có thể tải trực tiếp tại link challenge ở trên.

## Phân tích

Định dạng ZIP cho phép gắn một đoạn **comment** cho cả file nén. Comment này nằm trong bản ghi *End of Central Directory* (EOCD), là phần **cuối cùng** của file ZIP. Đây chính là "lời nhắn cuối file" mà tên bài nhắc tới.

Comment không phải là một file nén bên trong, nên mở `archive.zip` bằng trình quản lý file thì chỉ thấy `readme.txt`. Nhưng `unzip` sẽ in comment ra ngay khi giải nén:

```bash
unzip archive.zip
```

![unzip archive.zip](images/01-unzip-comment.png)

Dòng in ra ngay sau `Archive: archive.zip` (trước `extracting: readme.txt`) chính là comment, và đó là flag.

## Flag

```text
CODE_TOAN_BUG{even_zip_comments_count}
```

## Bài học rút ra

- Có thể xem comment mà không cần giải nén bằng `unzip -z archive.zip` hoặc `zipinfo archive.zip`.
- Với file ZIP, ngoài nội dung các file bên trong, hãy kiểm tra cả **metadata của file nén**: comment, tên file, thời gian sửa, extra field.
- Vì comment nằm ở cuối file, `strings archive.zip | tail` hoặc `xxd archive.zip | tail` cũng thấy được.
