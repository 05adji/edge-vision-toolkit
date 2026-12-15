import cv2
import time

def run_video_reader(source=0, max_width=640):
    cap = cv2.VideoCapture(source)
    if not cap.isOpened():
        print(f"Error: Gagal membuka sumber video {source}")
        return

    prev_time = time.time()

    while True:
        ret, frame = cap.read()
        if not ret:
            break  # Video selesai atau kamera terputus

        # 1. Resize terkontrol (menjaga rasio aspek)
        h, w = frame.shape[:2]
        if w > max_width:
            scale = max_width / w
            frame = cv2.resize(frame, (max_width, int(h * scale)))

        # 2. Hitung FPS
        curr_time = time.time()
        dt = curr_time - prev_time
        fps = 1 / dt if dt > 0 else 0
        prev_time = curr_time

        # Tampilkan teks FPS di pojok kiri atas
        cv2.putText(frame, f"FPS: {fps:.1f}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

        cv2.imshow("Edge Vision - Day 2", frame)

        # Tekan tombol 'q' di keyboard untuk keluar
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    # 0 = webcam default. Jika pakai video, ganti misal "data/samples/test.mp4"
    run_video_reader(source=0)