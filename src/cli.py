import argparse
from counter import run_counter
from benchmark import run_benchmark

def main():
    parser = argparse.ArgumentParser(description="Edge Visual Inspection & Counting Toolkit")
    parser.add_argument("--mode", choices=["count", "benchmark"], required=True, help="Pilih mode eksekusi")
    parser.add_argument("--source", default="0", help="Index webcam (0) atau path file video")
    parser.add_argument("--max-width", type=int, default=640, help="Lebar maksimal frame (piksel)")
    args = parser.parse_args()

    source = int(args.source) if args.source.isdigit() else args.source

    if args.mode == "count":
        run_counter(source=source, max_width=args.max_width)
    elif args.mode == "benchmark":
        run_benchmark(source=source, max_width=args.max_width)

if __name__ == "__main__":
    main()