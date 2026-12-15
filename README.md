# Edge Visual Inspection & Counting Toolkit

Alat bantu ringan berbasis CPU untuk menghitung objek yang melintas garis batas (counting line) secara lokal.

## Instalasi
1. `python -m venv venv`
2. Aktifkan venv (`venv\Scripts\activate` di Windows)
3. `pip install -r requirements.txt`

## Cara Menjalankan
- **Mode Hitung (Default - Horizontal & CSV):**
  `python src/cli.py --mode count --source 0`
- **Mode Hitung (Vertikal & JSON):**
  `python src/cli.py --mode count --source 0 --orientation vertical --format json`
- **Mode Benchmark (Custom Resolusi):**
  `python src/cli.py --mode benchmark --source 0 --max-width 320`
- **Jalankan Semua Unit Test:**
  `python -m unittest discover tests`

## Benchmark & Keterbatasan Awal
- **Performa:** ~26.8 FPS (37.28 ms/frame) pada resolusi lebar maks 640px (CPU).
- **Failure Mode:** Perubahan cahaya ruangan mendadak memicu deteksi palsu pada `MOG2`.