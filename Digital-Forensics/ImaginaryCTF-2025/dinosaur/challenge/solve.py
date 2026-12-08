from pathlib import Path
import subprocess
import numpy as np
import matplotlib.pyplot as plt

base_dir = Path(__file__).resolve().parent
txt_path = base_dir.parent / "dist" / "STEGosaurus.txt"
if not txt_path.exists():
    txt_path = Path("STEGosaurus.txt")

with open(txt_path, "r") as f:
    words = f.read().split()

unique = sorted(set(words))
n = len(unique)
w2i = {w: i for i, w in enumerate(unique)}
grid = np.array([w2i[w] for w in words]).reshape((224, 224))

# 1. Spectral Clustering (Fiedler vector)
A = np.zeros((n, n), dtype=float)
for a, b in [(grid[:, :-1], grid[:, 1:]), (grid[:-1, :], grid[1:, :])]:
    np.add.at(A, (a.ravel(), b.ravel()), 1)
    np.add.at(A, (b.ravel(), a.ravel()), 1)
np.fill_diagonal(A, 0)

deg = A.sum(axis=1)
D_inv_sqrt = np.diag(1.0 / np.sqrt(deg + 1e-9))
L_norm = np.eye(n) - D_inv_sqrt @ A @ D_inv_sqrt
_, eigvecs = np.linalg.eigh(L_norm)
fiedler = eigvecs[:, 1]
f_norm = (fiedler - fiedler.min()) / (fiedler.max() - fiedler.min() + 1e-9)
full_gray = f_norm[grid]

# 2. Cắt vùng QR (87x87) -> gom về 29x29
crop = full_gray[134:221, 74:161]
small = crop.reshape(29, 3, 29, 3).mean(axis=(1, 3)) * 255.0

# 3. Adaptive Gaussian Thresholding 5x5 thuần NumPy (C = 6)
k = np.array([1, 4, 6, 4, 1], dtype=float)
kernel = np.outer(k, k) / 256.0
pad = np.pad(small, 2, mode="edge")
local_mean = sum(
    kernel[i, j] * pad[i:i+29, j:j+29]
    for i in range(5) for j in range(5)
)
bw = (small > (local_mean - 6)).astype(np.uint8)

# 4. Khôi phục các mẫu cố định của QR Version 3
finder = np.zeros((7, 7), dtype=np.uint8)
finder[1:6, 1:6] = 1
finder[2:5, 2:5] = 0

bw[0:7, 0:7] = finder
bw[0:7, 22:29] = finder
bw[22:29, 0:7] = finder
bw[7, 0:8] = 1; bw[0:8, 7] = 1
bw[7, 21:29] = 1; bw[0:8, 21] = 1
bw[21, 0:8] = 1; bw[21:29, 7] = 1
for i in range(8, 21):
    bw[6, i] = i % 2
    bw[i, 6] = i % 2
bw[20:25, 20:25] = 0; bw[21:24, 21:24] = 1; bw[22, 22] = 0
bw[21, 8] = 0

# 5. Lưu ảnh và quét bằng zbarimg
qr_pad = np.pad(bw, 4, mode="constant", constant_values=1)
qr_big = np.repeat(np.repeat(qr_pad, 10, axis=0), 10, axis=1)
out_path = base_dir / "qr_decoded.png"
plt.imsave(out_path, qr_big, cmap="gray", vmin=0, vmax=1)

res = subprocess.run(["zbarimg", "-q", str(out_path)], capture_output=True, text=True)
print(res.stdout.strip())
