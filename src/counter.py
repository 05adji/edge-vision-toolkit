import cv2
import csv
import time
from tracker import CentroidTracker

def run_counter(source=0, max_width=640, log_file="count_log.csv"):
    cap = cv2.VideoCapture(source)
    bg_sub = cv2.createBackgroundSubtractorMOG2(history=500, varThreshold=50, detectShadows=False)
    tracker = CentroidTracker(max_distance=60)

    counted_ids = set()  # Menyimpan ID yang sudah terhitung
    total_count = 0

    # Siapkan file CSV
    with open(log_file, mode="w", newline="") as f:
        csv.writer(f).writerow(["timestamp", "track_id", "total_count"])

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        h, w = frame.shape[:2]
        if w > max_width:
            scale = max_width / w
            frame = cv2.resize(frame, (max_width, int(h * scale)))
            h, w = frame.shape[:2]

        line_y = h // 2  # Garis hitung horizontal di tengah layar
        mask = bg_sub.apply(frame)
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        centroids = []
        for cnt in contours:
            if cv2.contourArea(cnt) < 1500:
                continue
            x, y, bw, bh = cv2.boundingRect(cnt)
            centroids.append((x + bw // 2, y + bh // 2))
            cv2.rectangle(frame, (x, y), (x + bw, y + bh), (0, 255, 0), 2)

        # Update tracker dengan semua titik pusat
        objects = tracker.update(centroids)

        # Gambar garis hitung
        cv2.line(frame, (0, line_y), (w, line_y), (0, 0, 255), 2)

        for obj_id, (cx, cy) in objects.items():
            cv2.putText(frame, f"ID {obj_id}", (cx - 10, cy - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 2)

            # Hitung jika melewati zona garis (toleransi 15 piksel) & belum pernah dihitung
            if abs(cy - line_y) < 15 and obj_id not in counted_ids:
                counted_ids.add(obj_id)
                total_count += 1
                with open(log_file, mode="a", newline="") as f:
                    csv.writer(f).writerow([time.strftime("%H:%M:%S"), obj_id, total_count])

        cv2.putText(frame, f"Total: {total_count}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 255), 2)
        cv2.imshow("Edge Counter - Day 4", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    run_counter(0)