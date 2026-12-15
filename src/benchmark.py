import cv2
import time
from tracker import CentroidTracker

def run_benchmark(source=0, num_frames=100, max_width=640):
    cap = cv2.VideoCapture(source)
    bg_sub = cv2.createBackgroundSubtractorMOG2(history=500, varThreshold=50, detectShadows=False)
    tracker = CentroidTracker(max_distance=60)

    latencies = []
    print(f"Memulai benchmark untuk {num_frames} frame...")

    for _ in range(num_frames):
        start = time.perf_counter()
        ret, frame = cap.read()
        if not ret:
            break

        h, w = frame.shape[:2]
        if w > max_width:
            scale = max_width / w
            frame = cv2.resize(frame, (max_width, int(h * scale)))

        mask = bg_sub.apply(frame)
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        centroids = [
            (x + bw // 2, y + bh // 2)
            for cnt in contours if cv2.contourArea(cnt) >= 1500
            for x, y, bw, bh in [cv2.boundingRect(cnt)]
        ]
        tracker.update(centroids)

        latencies.append((time.perf_counter() - start) * 1000)  # dalam milidetik (ms)

    cap.release()
    avg_ms = sum(latencies) / len(latencies)
    avg_fps = 1000 / avg_ms
    print(f"Hasil -> Rata-rata Latensi: {avg_ms:.2f} ms/frame | Rata-rata FPS: {avg_fps:.1f}")

if __name__ == "__main__":
    run_benchmark(0)