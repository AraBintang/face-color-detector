import cv2

def tampilkan_ke_layar(frame, wajah, warna):
    height, width, _ = frame.shape

    cx = width // 2
    cy = height // 2

    # ===== CROSSHAIR =====
    cv2.line(frame, (cx - 20, cy), (cx + 20, cy), (0, 255, 255), 2)
    cv2.line(frame, (cx, cy - 20), (cx, cy + 20), (0, 255, 255), 2)

    # ===== AREA SCAN (kotak kecil) =====
    cv2.rectangle(frame, (cx-10, cy-10), (cx+10, cy+10), (0, 255, 255), 2)

    # ===== WAJAH =====
    if wajah is not None:
        x, y, w, h = wajah
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.putText(frame, "Wajah", (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    # ===== TEKS WARNA =====
    cv2.putText(frame, f"Warna: {warna}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2)

    cv2.imshow("Deteksi Wajah & Warna", frame)