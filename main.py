from camera.camera import get_camera, get_frame
from detection.face_detection import detect_faces
from detection.color_detection import detect_color_center
from ui.ui import tampilkan_ke_layar
import cv2

cap = get_camera()

print("Arahkan objek ke tanda + untuk deteksi warna")
print("Tekan 'q' untuk keluar")

while True:
    frame = get_frame(cap)

    if frame is None:
        break

    # ===== DETEKSI WAJAH =====
    faces = detect_faces(frame)
    wajah = faces[0] if len(faces) > 0 else None

    # ===== DETEKSI WARNA DI TENGAH =====
    warna = detect_color_center(frame)

    # ===== TAMPILKAN =====
    tampilkan_ke_layar(frame, wajah, warna)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()