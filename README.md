# CrowdSense-AI 🧠

> Real-time people counting and crowd density analysis using YOLOv8 instance segmentation, ByteTrack, and zone-based monitoring — built for surveillance, safety, and smart city applications.

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Segmentation-purple?style=flat-square)
![Supervision](https://img.shields.io/badge/Supervision-0.22+-teal?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
![Platform](https://img.shields.io/badge/Platform-Kaggle%20%7C%20Colab%20%7C%20Local-orange?style=flat-square)

---

## Overview

CrowdSense-AI is a computer vision pipeline that goes beyond simple bounding-box detection. It uses **instance segmentation masks** to identify each individual person in a scene, assigns **persistent tracking IDs** via ByteTrack, counts people across **custom ROI zones**, and builds a **cumulative density heatmap** — all rendered live onto the output video with a multi-element HUD.

This project is part of the **Week 2 — Instance Segmentation & Tracking** series of my LinkedIn AI Portfolio roadmap.

---

## Demo

| Annotated Output | Density Heatmap |
|:---:|:---:|
| ![annotated](assets/annotated_sample.png) | ![heatmap](assets/heatmap_sample.png) |

> HUD elements: live stats panel (top-left), density heatmap PiP (top-right), crowd signal indicators (bottom-left), ROI + zone boundaries overlaid on frame.

---

## Features

- **Instance segmentation** — per-person masks using YOLOv8x-seg (not just boxes)
- **ByteTrack integration** — persistent unique IDs across frames, even through occlusion
- **Custom ROI** — visual polygon selector tool; model only processes inside your defined area
- **Zone-based counting** — split ROI into Zone A / Zone B with independent people counts
- **Density heatmap** — cumulative per-pixel heatmap built from segmentation masks
- **Live HUD overlay** — stats panel, mini heatmap PiP, and crowd signal indicators (LOW / MEDIUM / HIGH)
- **Analytics plots** — per-frame crowd count, Zone A vs B comparison, exported as PNG
- **Modular notebook** — 11 clean cells, easy to adapt to any video source

---

## Project Structure

```
CrowdSense-AI/
│
├── assets/                         # Sample output images
│   ├── annotated_sample.png        # Annotated video frame with HUD
│   └── heatmap_sample.png          # Cumulative density heatmap
│
├── input_samples/                  # Sample input videos for testing
│   └── crowd_sample.mp4
│
├── notebooks/                      # Main Kaggle/Colab notebook
│   └── crowdsense_ai.ipynb
│
├── tools/                          # Utility scripts
│   └── getcor.py                   # Interactive ROI polygon selector
│
├── LICENSE
└── README.md
```

---

## Quickstart

### 1. Clone the repo

```bash
git clone https://github.com/QadeerDev/CrowdSense-AI.git
cd CrowdSense-AI
```

### 2. Install dependencies

```bash
pip install ultralytics supervision opencv-python matplotlib
```

### 3. Select your ROI (optional but recommended)

```bash
python tools/getcor.py
```

Click points on the frame to draw your polygon, press **ENTER** to confirm. Copy the printed coordinates into Cell 3 of the notebook.

### 4. Run the notebook

Open `notebooks/crowdsense_ai.ipynb` in Kaggle, Colab, or JupyterLab. Update `SOURCE_VIDEO` in Cell 3 with your video path, then run all cells top to bottom.

---

## Configuration (Cell 3)

| Parameter | Default | Description |
|---|---|---|
| `SOURCE_VIDEO` | — | Path to input video |
| `FRAME_W / FRAME_H` | 1280 / 720 | Output resolution |
| `CONFIDENCE` | 0.25 | Detection confidence threshold |
| `IOU_THRESHOLD` | 0.40 | NMS IoU threshold |
| `MAX_FRAMES` | None | Limit frames processed (None = full video) |
| `ROI_POLYGON` | — | Paste output from `getcor.py` |
| `ZONE_A / ZONE_B` | — | Sub-zone polygons inside ROI |

---

## Pipeline Architecture

```
Video Input
    │
    ▼
Frame Resize → ROI Mask (bitwise_and)
    │
    ▼
YOLOv8x-seg  (imgsz=1280, conf=0.25)
    │
    ├── Bounding boxes
    ├── Segmentation masks  ──► Density Heatmap accumulator
    │
    ▼
ByteTrack  →  Persistent IDs
    │
    ├── Zone A trigger count
    ├── Zone B trigger count
    │
    ▼
Annotated Frame
    ├── Masks + Boxes + Labels
    ├── Zone polygons
    ├── ROI boundary
    ├── HUD panel (top-left)
    ├── Heatmap PiP (top-right)
    └── Crowd signals (bottom-left)
    │
    ▼
Output Video + Heatmap PNG + Analytics PNG
```

---

## Output Files

| File | Description |
|---|---|
| `crowdsense_output.mp4` | Fully annotated output video |
| `crowd_heatmap.png` | Cumulative density heatmap image |
| `crowd_analytics.png` | Per-frame count + Zone A vs B plots |

---

## Crowd Signal Thresholds

Signals (LOW / MEDIUM / HIGH) are shown per zone and for total count. Default thresholds in `draw_signals()`:

| Level | Count | Color |
|---|---|---|
| LOW | ≤ 3 | Green |
| MEDIUM | 4 – 7 | Yellow |
| HIGH | 8+ | Red |

Tune these values in Cell 7 to match your specific scene density.

---

## Model Selection

| Model | Size | Best For |
|---|---|---|
| `yolov8n-seg` | 12 MB | Fast prototyping |
| `yolov8m-seg` | 50 MB | Balanced speed/accuracy |
| `yolov8x-seg` | 130 MB | Best accuracy (recommended) |

---

## Tools

### `tools/getcor.py` — ROI Polygon Selector

Interactive OpenCV tool to visually draw a polygon on any video frame.

```
Controls:
  Left Click  →  place a point
  ENTER       →  confirm polygon and print coordinates
  ESC         →  reset all points
  Q           →  quit
```

Prints ready-to-paste `ROI_POLYGON` numpy array for Cell 3.

> Requires a display (local machine). For headless environments, use a Matplotlib-based alternative.

---

## Requirements

```
ultralytics>=8.0.0
supervision>=0.22.0
opencv-python>=4.8.0
matplotlib>=3.7.0
numpy>=1.24.0
```

---

## Part of the LinkedIn AI Portfolio Series

This project is **Day 1 of Week 2** in a structured computer vision roadmap:

- Week 1 — Object Detection & Speed Estimation
  - Day 1: Fire & smoke detection (YOLO11m)
  - Day 2: Vehicle speed estimation (YOLOv8x + ByteTrack)
  - Day 3: Face mask detection (MobileNetV2)
- **Week 2 — Instance Segmentation & Tracking**
  - **Day 1: People counting in crowded areas (YOLOv8x-seg) ← this project**

Follow along on [LinkedIn](https://www.linkedin.com/in/your-profile) | [GitHub](https://github.com/QadeerDev)

---

## License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for full details.

```
MIT License

Copyright (c) 2026 Muhammad Qadeer

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## Author

**Muhammad Qadeer**
AI/ML Engineer | Computer Vision Researcher | GIFT University

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/your-profile)
[![GitHub](https://img.shields.io/badge/GitHub-QadeerDev-black?style=flat-square&logo=github)](https://github.com/QadeerDev)
[![Kaggle](https://img.shields.io/badge/Kaggle-Profile-20BEFF?style=flat-square&logo=kaggle)](https://www.kaggle.com/your-profile)

---

*If this project helped you, consider giving it a star ⭐*
