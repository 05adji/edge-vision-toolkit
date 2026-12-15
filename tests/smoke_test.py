import cv2
import numpy as np

# Membuat gambar hitam kosong 100x100 piksel untuk tes
dummy_frame = np.zeros((100, 100, 3), dtype=np.uint8)
assert dummy_frame.shape == (100, 100, 3), "Ukuran frame tidak sesuai"

print(f"Smoke test PASSED! OpenCV: {cv2.__version__}, NumPy: {np.__version__}")