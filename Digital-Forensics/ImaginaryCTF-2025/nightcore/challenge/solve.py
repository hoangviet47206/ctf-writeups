from pathlib import Path
import subprocess
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import signal
from scipy.io import wavfile

base_dir = Path(__file__).resolve().parent
dist_dir = base_dir.parent / "dist"

mp3_path = dist_dir / "nightcore.mp3"
wav_path = base_dir / "nightcore.wav"
xlsx_path = dist_dir / "Grid frequency data - BB.xlsx"

# 1. Chuyển MP3 sang WAV bằng ffmpeg nếu chưa có
if not wav_path.exists():
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp3_path), str(wav_path)],
        check=True,
    )

fs, data = wavfile.read(wav_path)
if data.ndim > 1:
    data = data[:, 0]
data = data.astype(np.float64)

# 2. Vẽ spectrogram dải tần thấp (40 - 250 Hz) để kiểm tra tín hiệu ENF
f_spec, t_spec, Sxx = signal.spectrogram(data, fs, nperseg=fs * 2, noverlap=fs)
mask_spec = (f_spec >= 40) & (f_spec <= 250)

plt.figure(figsize=(10, 4.5))
plt.pcolormesh(
    t_spec,
    f_spec[mask_spec],
    10 * np.log10(Sxx[mask_spec] + 1e-12),
    shading="gouraud",
    cmap="inferno",
)
plt.title("Low Frequency Spectrogram (40 - 250 Hz)")
plt.ylabel("Frequency [Hz]")
plt.xlabel("Time [sec]")
plt.colorbar(label="dB")
plt.tight_layout()
plt.savefig(base_dir / "enf_check.png", dpi=150)
plt.close()

# 3. Chạy FFT tìm đỉnh tần số trong khoảng quanh 50 Hz (45 - 55 Hz)
n = len(data)
fft_vals = np.abs(np.fft.fft(data)[: n // 2]) / n
fft_vals[1:-1] *= 2
freqs = np.fft.fftfreq(n, 1 / fs)[: n // 2]

mask = (freqs >= 45) & (freqs <= 55)
peak_freq = freqs[mask][np.argmax(fft_vals[mask])]
print(f"Peak ENF: {peak_freq:.4f} Hz")

# 4. Đối chiếu bảng tần số lưới điện Bikini Bottoms
df = pd.read_excel(xlsx_path)
t = df["unix epoc"].values
f = df["Bikini Bottoms"].values

for i in range(len(f) - 1):
    if (f[i] >= peak_freq >= f[i + 1]) or (f[i] <= peak_freq <= f[i + 1]):
        ratio = (peak_freq - f[i]) / (f[i + 1] - f[i])
        exact_ts = int(round(t[i] + ratio * (t[i + 1] - t[i])))
        trend = "giam" if f[i + 1] < f[i] else "tang"
        print(f"[{trend}] ictf{{{exact_ts}}}")
