# AI-Powered Vehicle Detection and Collision Warning System

## Overview

This project aims to develop an AI-powered wearable system that detects nearby vehicles and obstacles and provides warnings to the wearer about potential collision risks.

The system will use computer vision and edge AI to identify surrounding objects, track their movement and assess potential hazards.

## Objectives

- Detect vehicles and other obstacles using computer vision.
- Identify and track individual objects across video frames.
- Estimate object movement and approaching vehicles.
- Assess potential collision risks.
- Provide audio alerts to warn the wearer.
- Explore deployment on embedded hardware.

## Technologies

- Python
- OpenCV
- YOLO (Ultralytics)
- Object Tracking
- Edge AI
- Raspberry Pi (planned hardware platform)

## Current Progress

- Set up the Python development environment.
- Installed YOLO and OpenCV.
- Tested pretrained YOLO on static road images.
- Explored the IDD Lite dataset containing Indian road scenes.
- Evaluated object detection results and identified detection limitations.

## Project Roadmap

1. Object detection on road images.
2. Real-time object detection.
3. Object tracking.
4. Motion estimation and distance estimation.
5. Collision risk assessment.
6. Audio warning system.
7. Embedded hardware integration.

## Getting Started

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd Vehicle_Detection
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install ultralytics opencv-python
```

Run the detection scripts:

```bash
python detect.py
```

## Dataset

Experiments currently use IDD Lite, an Indian road-scene dataset.

The dataset is not included in this repository. Download it separately from the official IDD portal.

## Status

Under active development.
