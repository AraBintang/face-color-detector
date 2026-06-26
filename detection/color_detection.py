import cv2
import numpy as np

def detect_color_center(frame):
    height, width, _ = frame.shape

    # titik tengah
    cx = width // 2
    cy = height // 2

    # ambil area kecil di tengah
    area = frame[cy-10:cy+10, cx-10:cx+10]

    hsv = cv2.cvtColor(area, cv2.COLOR_BGR2HSV)

    # rata-rata HSV
    avg_h = int(np.mean(hsv[:, :, 0]))
    avg_s = int(np.mean(hsv[:, :, 1]))
    avg_v = int(np.mean(hsv[:, :, 2]))

    # ===== DETEKSI WARNA =====

    # hitam & putih
    if avg_v < 50:
        return "Hitam"
    elif avg_s < 50 and avg_v > 180:
        return "Putih"

    # warna berdasarkan hue
    if (0 <= avg_h <= 10) or (170 <= avg_h <= 180):
        return "Merah"
    elif 11 <= avg_h <= 25:
        return "Oranye"
    elif 26 <= avg_h <= 35:
        return "Kuning"
    elif 36 <= avg_h <= 85:
        return "Hijau"
    elif 86 <= avg_h <= 130:
        return "Biru"
    elif 131 <= avg_h <= 160:
        return "Ungu"
    else:
        return "Tidak Diketahui"