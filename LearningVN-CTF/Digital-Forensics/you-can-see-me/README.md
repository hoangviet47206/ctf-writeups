# you can see me ??

| | |
|---|---|
| **Nền tảng** | [LearningVN CTF](https://ctf.learningvn.com/challenges#you%20can%20see%20me%20??-19) |
| **Mảng** | Digital Forensics |
| **File đề** | `eye` (ELF binary) |
| **Công cụ** | `strings`, `grep` |
| **Định dạng flag** | `CODE_TOAN_BUG{...}` |

> File đề không được đính kèm trong repo. Bạn có thể tải trực tiếp tại link challenge ở trên.

## Phân tích

File `eye` là một file thực thi ELF trên Linux. Khi chạy `strings`, kết quả có tên các section quen thuộc của ELF như `.text`, `.rodata`, `.data`, `.bss`...

Cũng như bài [Chuỗi Ẩn](../chuoi-an/), các chuỗi được viết sẵn trong source code sẽ được lưu nguyên dạng plaintext trong section `.rodata`. Vì vậy chỉ cần `strings` rồi lọc theo prefix của flag:

```bash
strings eye | grep "CODE"
```

![strings eye | grep CODE](images/01-strings-grep.png)

## Flag

```text
CODE_TOAN_BUG{this_is_a_sample_flager!}
```

## Bài học rút ra

- Với file thực thi, nên chạy `strings` đầu tiên, trước khi mở disassembler như Ghidra hay IDA.
- Nếu flag bị mã hoá hoặc ghép lúc runtime thì `strings` sẽ không thấy. Khi đó cần phân tích tĩnh (Ghidra) hoặc debug (`gdb`, `ltrace`) để xem chương trình xử lý chuỗi thế nào.
