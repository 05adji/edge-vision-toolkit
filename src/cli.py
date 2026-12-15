import argparse
from counter import run_counter
from benchmark import run_benchmark

def main():
    parser = argparse.ArgumentParser(description="Edge Visual Inspection & Counting Toolkit")
    parser.add_argument("--mode", choices=["count", "benchmark"], required=True, help="Pilih mode eksekusi")
    parser.add_argument("--source", default="0", help="Index webcam (0) atau path file video")
    parser.add_argument("--max-width", type=int, default=640, help="Lebar maksimal frame (piksel)")
    parser.add_argument("--format", choices=["csv", "json"], default="csv", help="Format file log")
    parser.add_argument("--orientation", choices=["horizontal", "vertical"], default="horizontal", help="Arah garis hitung")
    args = parser.parse_args()

    source = int(args.source) if args.source.isdigit() else args.source

    if args.mode == "count":
        log_file = f"count_log.{args.format}"
        run_counter(source=source, max_width=args.max_width, log_file=log_file, log_format=args.format, orientation=args.orientation)
    elif args.mode == "benchmark":
        run_benchmark(source=source, max_width=args.max_width)

if __name__ == "__main__":
    main()