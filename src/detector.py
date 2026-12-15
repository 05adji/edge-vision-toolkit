import cv2

def run_detector(source=0, max_width=640):
    cap = cv2.VideoCapture(source)
    # Inisialisasi pendeteksi objek bergerak (Background Subtractor)
    bg_subtractor = cv2.createBackgroundSubtractorMOG2(history=500, varThreshold=50, detectShadows=False)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Resize terkontrol (seperti Hari 2)
        h, w = frame.shape[:2]
        if w > max_width:
            scale = max_width / w
            frame = cv2.resize(frame, (max_width, int(h * scale)))

        # 1. Pisahkan objek bergerak (putih) dari latar belakang (hitam)
        mask = bg_subtractor.apply(frame)

        # 2. Cari kontur (bentuk) dari area putih
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        for cnt in contours:
            # Abaikan objek yang terlalu kecil (noise)
            if cv2.contourArea(cnt) < 1500:
                continue

            # Buat kotak pembatas (bounding box) & titik pusat (centroid)
            x, y, bw, bh = cv2.boundingRect(cnt)
            cx, cy = x + bw // 2, y + bh // 2

            cv2.rectangle(frame, (x, y), (x + bw, y + bh), (0, 255, 0), 2)
            cv2.circle(frame, (cx, cy), 4, (0, 0, 255), -1)

        cv2.imshow("Deteksi Objek", frame)
        cv2.imshow("Mask (Hitam-Putih)", mask)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    run_detector(0)