# Ảnh biết nói

| | |
|---|---|
| **Nền tảng** | [LearningVN CTF](https://ctf.learningvn.com/challenges#%E1%BA%A2nh%20bi%E1%BA%BFt%20n%C3%B3i-113) |
| **Mảng** | Digital Forensics |
| **File đề** | `cat.png` |
| **Công cụ** | `strings` |
| **Định dạng flag** | `CODE_TOAN_BUG{...}` |

> File đề không được đính kèm trong repo. Bạn có thể tải trực tiếp tại link challenge ở trên.

## Phân tích

File đề là một ảnh PNG bình thường. Tên bài là "Ảnh biết nói", nên mình đoán thông tin được giấu trong **metadata** của ảnh chứ không nằm trong phần pixel.

File PNG được chia thành nhiều **chunk**, mỗi chunk có một tên 4 ký tự: `IHDR` (thông tin ảnh), `IDAT` (dữ liệu pixel), `IEND` (kết thúc file)... Ngoài ra còn có các chunk văn bản `tEXt`, `zTXt`, `iTXt` để lưu metadata dạng `keyword` + `text`. Chunk `tEXt` lưu chữ ở dạng plaintext nên `strings` đọc được luôn:

```bash
strings cat.png
```

![strings cat.png](images/01-strings-png.png)

Kết quả có chunk `tEXt` với keyword `Comment`, và nội dung ngay sau đó là flag. Ký tự `w` ở cuối dòng không thuộc flag: đó là byte CRC của chunk tình cờ in được thành chữ.

## Flag

```text
CODE_TOAN_BUG{metadata_tells_all}
```

## Bài học rút ra

- Với file ảnh, hãy kiểm tra **metadata** trước khi nghĩ tới các kỹ thuật stego phức tạp như LSB.
- Có thể đọc metadata gọn hơn bằng `exiftool cat.png` (hiện rõ trường `Comment`) hoặc `pngcheck -t cat.png` (in nội dung các chunk text).
- `strings` cho kết quả lẫn cả byte rác (tên chunk, CRC...), nên khi chép flag cần để ý điểm đầu và điểm cuối của nó.
