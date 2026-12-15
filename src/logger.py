import csv
import json
import time

class CountLogger:
    def __init__(self, filepath, fmt="csv"):
        self.filepath = filepath
        self.fmt = fmt
        self.records = []

        if self.fmt == "csv":
            with open(self.filepath, mode="w", newline="") as f:
                csv.writer(f).writerow(["timestamp", "track_id", "total_count"])

    def log(self, track_id, total_count):
        entry = {
            "timestamp": time.strftime("%H:%M:%S"),
            "track_id": track_id,
            "total_count": total_count
        }
        self.records.append(entry)

        if self.fmt == "csv":
            with open(self.filepath, mode="a", newline="") as f:
                csv.writer(f).writerow([entry["timestamp"], entry["track_id"], entry["total_count"]])
        elif self.fmt == "json":
            with open(self.filepath, mode="w") as f:
                json.dump(self.records, f, indent=2)