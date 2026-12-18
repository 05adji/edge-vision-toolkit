import argparse
import os
from counter import run_counter
from benchmark import run_benchmark
from detector import MOG2Detector, ONNXDetector


def main():
    parser = argparse.ArgumentParser(description="Edge Visual Inspection & Counting Toolkit")
    parser.add_argument("--mode", choices=["count", "benchmark"], required=True, help="Execution mode")
    parser.add_argument("--source", default="0", help="Webcam index (0) or video file path")
    parser.add_argument("--max-width", type=int, default=640, help="Maximum frame width in pixels")
    parser.add_argument("--format", choices=["csv", "json"], default="csv", help="Output log file format")
    parser.add_argument("--orientation", choices=["horizontal", "vertical"], default="horizontal", help="Counting line orientation")
    parser.add_argument("--detector", choices=["mog2", "onnx"], default="mog2", help="Object detector backend")
    parser.add_argument("--model", default=None, help="Path to .onnx model file (required for --detector onnx)")
    parser.add_argument("--classes", type=int, nargs="+", default=None, help="Target class IDs to filter (e.g., 0 for person)")
    args = parser.parse_args()

    source = int(args.source) if args.source.isdigit() else args.source

    if args.mode == "count":
        log_file = f"count_log.{args.format}"

        if args.detector == "onnx":
            if not args.model:
                parser.error("--model is required when using --detector onnx")
            if not os.path.isfile(args.model):
                parser.error(f"Model file not found: {args.model}")
            try:
                detector = ONNXDetector(args.model, target_classes=args.classes)
            except ValueError as err:
                parser.error(str(err))
        else:
            detector = MOG2Detector()

        run_counter(
            source=source, max_width=args.max_width, log_file=log_file,
            log_format=args.format, orientation=args.orientation, detector=detector
        )
    elif args.mode == "benchmark":
        run_benchmark(source=source, max_width=args.max_width)


if __name__ == "__main__":
    main()