import cv2
from tracker import CentroidTracker
from logger import CountLogger

def run_counter(source=0, max_width=640, log_file="count_log.csv", log_format="csv", orientation="horizontal"):
    cap = cv2.VideoCapture(source)
    bg_sub = cv2.createBackgroundSubtractorMOG2(history=500, varThreshold=50, detectShadows=False)
    tracker = CentroidTracker(max_distance=60)
    logger = CountLogger(log_file, fmt=log_format)

    counted_ids = set()
    total_count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        h, w = frame.shape[:2]
        if w > max_width:
            scale = max_width / w
            frame = cv2.resize(frame, (max_width, int(h * scale)))
            h, w = frame.shape[:2]
        mask = bg_sub.apply(frame)
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        centroids = []
        for cnt in contours:
            if cv2.contourArea(cnt) < 1500:
                continue
            x, y, bw, bh = cv2.boundingRect(cnt)
            centroids.append((x + bw // 2, y + bh // 2))
            cv2.rectangle(frame, (x, y), (x + bw, y + bh), (0, 255, 0), 2)

        objects = tracker.update(centroids)

        # Tentukan posisi dan gambar garis sesuai orientasi
        if orientation == "vertical":
            line_pos = w // 2
            cv2.line(frame, (line_pos, 0), (line_pos, h), (0, 0, 255), 2)
        else:
            line_pos = h // 2
            cv2.line(frame, (0, line_pos), (w, line_pos), (0, 0, 255), 2)

        for obj_id, (cx, cy) in objects.items():
            cv2.putText(frame, f"ID {obj_id}", (cx - 10, cy - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 2)

            # Pilih sumbu yang dicek: cx untuk vertikal, cy untuk horizontal
            coord = cx if orientation == "vertical" else cy

            if abs(coord - line_pos) < 15 and obj_id not in counted_ids:
                counted_ids.add(obj_id)
                total_count += 1
                logger.log(obj_id, total_count)

        cv2.putText(frame, f"Total: {total_count}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 255), 2)
        cv2.imshow("Edge Counter", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()