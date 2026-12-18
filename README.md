# Edge Visual Inspection & Counting Toolkit

A lightweight, edge-ready Python toolkit for real-time object counting and benchmarking using either classic background subtraction (`MOG2`) or AI inference (`ONNX`).

## Features
- **Dual Detector Backends:** Switch between lightweight `MOG2` (CPU-friendly) and `ONNX` (YOLOv8-based) detection.
- **Class Filtering & Validation:** Filter specific COCO/custom class IDs via `--classes` with automatic range validation.
- **Flexible Counting Line:** Supports `horizontal` and `vertical` counting lines with `csv` or `json` logging.

## Installation

1. Clone the repository and install core dependencies:
   ```bash
   git clone [https://github.com/05adji/edge-vision-toolkit.git](https://github.com/05adji/edge-vision-toolkit.git)
   cd edge-vision-toolkit
   pip install -r requirements.txt