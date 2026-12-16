# grammar

| | |
|---|---|
| **Nền tảng** | [LA CTF 2026](https://github.com/uclaacm/lactf-archive/tree/main/2026/misc/grammar) |
| **Mảng** | Misc |
| **File đề** | [`dist/grammar-notes.txt`](dist/grammar-notes.txt), [`dist/tree.png`](dist/tree.png) |
| **Công cụ** | Phân tích thủ công (Context-Free Grammar / Parse Tree) |
| **Định dạng flag** | `lactf{...}` |

## Đề bài

> Inspired by CS 131 Programming Languages, I decided to make a context-free grammar in EBNF for my flag! But it looks like some squirrels have eaten away at the parse tree...

## Phân tích

### Bước 1: Đọc luật văn phạm EBNF và cấu trúc cây cú pháp

Đề cho hai file là bảng luật văn phạm [`dist/grammar-notes.txt`](dist/grammar-notes.txt) và hình cây cú pháp bị xóa hết nhãn [`dist/tree.png`](dist/tree.png):

![Cây cú pháp parse tree trong đề bài](dist/tree.png)

Từ [`dist/grammar-notes.txt`](dist/grammar-notes.txt), ta rút ra các quy tắc chính:

- Khung flag có dạng `lactf{word_word_...}`. Nhìn tầng ngay dưới nút gốc trên `tree.png`, cây tách ra **7 nhánh chính**:
  - Nhánh 1 (6 ô vuông): `lactf{`
  - Nhánh 3 và 5 (mỗi nhánh 1 ô vuông): hai dấu `_`
  - Nhánh 7 (1 ô vuông): dấu `}`
  - Các nhánh **2, 4, 6** chính là **3 từ** cần giải mã.
- Các hình tròn **cùng màu** đại diện cho cùng một ký hiệu không kết thúc (nonterminal), trừ màu đen có thể là bất kỳ ký hiệu nào. Thứ tự các nút màu của 3 từ lần lượt là `ABACDE` (từ 1), `BC` (từ 2) và `EAEA` (từ 3).
- Mỗi `fragment` chỉ thuộc 1 trong 5 dạng:
  - 1 nhánh con: `c` (`con`), `d` (`dig`)
  - 2 nhánh con: `cd` (`con, dig`), `vc` (`vow, con`), `vd` (`vow, dig`)
- Số hình tròn đen xếp chồng (độ sâu) ngay trên mỗi ô vuông quyết định trực tiếp ký tự của ô đó:

| Loại | 1 | 2 | 3 | 4 | 5 |
|---|:---:|:---:|:---:|:---:|:---:|
| Phụ âm (`con`) | `f` | `g` | `p` | `t` | `r` |
| Nguyên âm (`vow`) | `e` | `o` | `u` | | |
| Chữ số (`dig`) | `0` | `1` | `4` | `5` | |

### Bước 2: Xác định quy tắc của 5 màu

Dựa vào số nhánh con (1 hay 2) và độ sâu tối đa (`con` tới 5 tầng, `dig` tới 4 tầng, `vow` tối đa 3 tầng):

- **Nhóm 2 nhánh con (`cd`, `vc`, `vd`):**
  - **Xanh dương (`B`):** có cột bên trái sâu `5` tầng, mà chỉ `con` mới có độ sâu 5 -> `B = cd` (`con, dig`).
  - **Tím (`E`):** có cột bên phải sâu `5` tầng -> `E = vc` (`vow, con`).
  - **Xanh lá (`C`):** là màu 2 nhánh còn lại -> `C = vd` (`vow, dig`).
- **Nhóm 1 nhánh con (`c`, `d`):**
  - Còn lại **Vàng (`A`)** và **Đỏ (`D`)**. Cả hai màu đều chỉ có cột sâu từ `1` đến `4`. Khi thử ghép vào từ 3 (`E A E A`), nếu `A = c` (`con`) thì ta được `eggert`, còn nếu `A = d` thì ra chuỗi vô nghĩa `eg1er5`. Do đó chắc chắn `A = c` (`con`) và `D = d` (`dig`).

### Bước 3: Đếm số tầng từng cột để ghép flag

- **Từ 1 (`A B A C D E` = Vàng, Xanh dương, Vàng, Xanh lá, Đỏ, Tím):**
  - Vàng (`c`): `3` -> `p`
  - Xanh dương (`cd`): `5, 1` -> `r, 0`
  - Vàng (`c`): `1` -> `f`
  - Xanh lá (`vd`): `1, 4` -> `e, 5`
  - Đỏ (`d`): `4` -> `5`
  - Tím (`vc`): `2, 5` -> `o, r`
  - Ghép lại: `pr0fe55or`

- **Từ 2 (`B C` = Xanh dương, Xanh lá):**
  - Xanh dương (`cd`): `3, 3` -> `p, 4`
  - Xanh lá (`vd`): `3, 2` -> `u, 1`
  - Ghép lại: `p4u1`

- **Từ 3 (`E A E A` = Tím, Vàng, Tím, Vàng):**
  - Tím (`vc`): `1, 2` -> `e, g`
  - Vàng (`c`): `2` -> `g`
  - Tím (`vc`): `1, 5` -> `e, r`
  - Vàng (`c`): `4` -> `t`
  - Ghép lại: `eggert`

Ghép cả 3 từ vào khung `lactf{word_word_word}` là ra flag (tên giáo sư Paul Eggert dạy môn CS 131 tại UCLA).

## Flag

```text
lactf{pr0fe55or_p4u1_eggert}
```

## Bài học rút ra

- Với các bài giải mã dựa trên luật sinh (CFG/EBNF) bị ẩn nhãn, cách nhanh nhất là phân loại theo cấu trúc cây trước (số nhánh con, độ sâu cực đại) để loại trừ dần các trường hợp.
- Khi các ràng buộc về độ sâu không tách được 2 nhãn còn lại (`c` và `d`), chỉ cần thử ghép vào một từ ngắn có nghĩa để chốt ngay ánh xạ đúng.
