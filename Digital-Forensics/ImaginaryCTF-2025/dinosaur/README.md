# dinosaur

| | |
|---|---|
| **Nền tảng** | [ImaginaryCTF 2025](https://github.com/ImaginaryCTF/ImaginaryCTF-2025-Challenges/tree/main/Forensics/dinosaur) |
| **Mảng** | Digital Forensics / Steganography |
| **File đề** | [`dist/STEGosaurus.txt`](dist/STEGosaurus.txt) |
| **Script giải** | [`challenge/solve.py`](challenge/solve.py) |
| **Công cụ** | `file`, `strings`, `wc`, Python (`numpy`, `matplotlib`), `zbarimg` |
| **Định dạng flag** | `ictf{...}` |

## Đề bài

> Everyone has a favorite dinosaur, can you guess mine?

## Phân tích

### Bước 1: Kiểm tra file đề

Mình kiểm tra thử bằng `strings`, `file`, xem một đoạn ở đầu và cuối file rồi đếm tổng số từ:

```bash
strings STEGosaurus.txt | grep "ictf"
file STEGosaurus.txt
head -c 300 STEGosaurus.txt; echo ""
tail -c 300 STEGosaurus.txt; echo ""
wc -w STEGosaurus.txt
```

![Kiểm tra STEGosaurus.txt](images/01-recon.png)

- Tìm theo prefix `ictf` không thấy gì, `file` báo đây chỉ là file text ASCII nằm trên một dòng rất dài chứ không có file nào ghép ẩn bên trong.
- Xem đầu và cuối file thì thấy các chuỗi lặp đi lặp lại liên tiếp như `imagine`, `rooOreos`, `rooZyphen`, `breadThink`, `skullfire`, `harold`, `kek`... Đây đều là tên các custom emoji trên Discord.
- Đếm số từ bằng `wc -w` ra đúng `50176` từ. Để ý `50176 = 224 * 224` vừa khít một số chính phương, nên khả năng cao đây là một bức ảnh vuông `224x224` được ghép từ các emoji (mỗi từ tương ứng 1 ô ảnh).

### Bước 2: Dựng lại ảnh từ lưới chữ

Lọc các từ khác nhau trong file thì chỉ có tổng cộng **47 tên emoji**. Khó ở chỗ đề chỉ cho tên chữ chứ không cho ảnh gốc của từng emoji, nên mình không biết emoji nào sáng hay tối để tô màu trực tiếp.

Cách xử lý của mình là dựa vào vị trí đứng cạnh nhau của chúng trên lưới `224x224`: trên một bức ảnh, những emoji cùng tô cho vùng nền hoặc cùng tô cho vùng tối sẽ hay nằm liền kề nhau. Mình đếm tần suất các cặp emoji đứng cạnh nhau (ngang/dọc) để lập ma trận kề `47x47`, sau đó dùng **Spectral Clustering** (lấy vector Fiedler của ma trận Laplacian) để gán cho mỗi emoji một giá trị độ xám từ `0` đến `1` rồi vẽ lại lưới `224x224`.

Có một điểm cần để ý: về mặt toán học, nếu `v` là vector riêng thì `-v` cũng là vector riêng hợp lệ, nghĩa là thuật toán chỉ tách được 2 nhóm sáng/tối chứ chiều trắng - đen có thể bị ngược (ảnh âm bản). Nhiều công cụ quét như `zbarimg` không đọc được mã QR bị đảo màu (ô trắng trên nền đen), nên khi xuất ảnh kiểm tra mình cần để ý chọn đúng chiều ô đen trên nền trắng.

### Bước 3: Tách và khôi phục mã QR

Khi dựng được ảnh `224x224`, ngoài hình con khủng long thì ở vùng dưới giữa ảnh (`[134:221, 74:161]`, kích thước `87x87`) hiện ra một mã QR. Mỗi ô vuông nhỏ của QR chiếm `3x3` đơn vị trên lưới, gom trung bình lại sẽ được ma trận `29x29` (đúng kích thước chuẩn của **QR Version 3**).

Vì ảnh gốc ghép từ emoji nên độ tương phản không đều và bị lẫn vài ô nhiễu, quét ngay sẽ dễ lỗi. Mình xử lý thêm 2 bước trong script trước khi quét:

1. Dùng ngưỡng thích nghi cục bộ (**Adaptive Gaussian Thresholding** với cửa sổ `5x5`) để tách đen/trắng rõ hơn so với việc cắt cứng bằng một ngưỡng cố định.
2. Vẽ đè lại các phần khung cố định của chuẩn QR Version 3: 3 ô định vị `7x7` ở ba góc kèm viền trắng, hai đường timing ở hàng 6 / cột 6 và cụm alignment `5x5` ở góc dưới phải. Vài ô dữ liệu còn nhiễu nhẹ sẽ được cơ chế sửa lỗi của QR tự bù lại.

Chi tiết code xử lý và quét tự động bằng `zbarimg` nằm trong [`challenge/solve.py`](challenge/solve.py):

```bash
python3 challenge/solve.py
```

![Mã QR sau khi khôi phục](challenge/qr_decoded.png)

*(Tên file `STEGosaurus.txt` dùng để gợi ý hướng stego, còn con khủng long trong ảnh thật ra là Ankylosaurus đúng như nội dung flag.)*

## Flag

```text
ictf{get_baited_its_actually_an_ankylosaurus}
```

## Bài học rút ra

- Gặp file text gồm nhiều từ hoặc ký hiệu lặp lại thì nên đếm tổng số phần tử trước (`wc -w`, `wc -c`). Nếu ra số chính phương hoặc tách được thành tích `W * H` đẹp thì thường là dữ liệu lưới ảnh 2D.
- Với ảnh ghép (mosaic) bị mất bảng màu gốc, có thể tận dụng tần suất xuất hiện cạnh nhau giữa các ký hiệu rồi dùng Spectral Clustering để khôi phục tương quan sáng - tối (nhớ kiểm tra cả bản đảo màu).
- Khi khôi phục mã QR bị nhiễu bằng code, vẽ lại đúng các mẫu định vị cố định (Finder, Timing, Alignment) sẽ giúp `zbarimg` bắt được mã dễ hơn rất nhiều.
