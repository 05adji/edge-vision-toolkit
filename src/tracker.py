import math

class CentroidTracker:
    def __init__(self, max_distance=50):
        self.next_id = 0
        self.objects = {}  # Menyimpan {track_id: (cx, cy)}
        self.max_distance = max_distance

    def update(self, centroids):
        updated_objects = {}

        for cx, cy in centroids:
            matched_id = None
            # Cari objek lama yang paling dekat dengan titik pusat baru
            for obj_id, (ox, oy) in self.objects.items():
                dist = math.hypot(cx - ox, cy - oy)
                if dist < self.max_distance:
                    matched_id = obj_id
                    break

            if matched_id is not None:
                updated_objects[matched_id] = (cx, cy)
            else:
                updated_objects[self.next_id] = (cx, cy)
                self.next_id += 1

        self.objects = updated_objects
        return self.objects