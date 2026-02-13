# Installation & Deployment Guide

Complete guide for setting up the Phenotype Bio-Scanner on different platforms.

---

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [macOS Installation](#macos-installation)
3. [Linux Installation](#linux-installation)
4. [Windows Installation](#windows-installation)
5. [Verification](#verification)
6. [Running the Application](#running-the-application)
7. [Troubleshooting Installation](#troubleshooting-installation)
8. [Advanced Deployment](#advanced-deployment)

---

## Prerequisites

### All Platforms

- **Python 3.10 or higher**
- **Webcam** (built-in or USB)
- **4GB RAM minimum** (8GB recommended)
- **Internet connection** (for initial package installation)

### Check Python Version

```bash
python3 --version
# or
python --version
```

Should output: `Python 3.10.x` or higher

---

## macOS Installation

### Step 1: Install Homebrew (if not installed)

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

### Step 2: Install Python 3.10+

```bash
brew install python@3.11
```

### Step 3: Navigate to Project Directory

```bash
cd /Users/ashwinasthana/Desktop/Phenotype
```

### Step 4: Create Virtual Environment

```bash
python3 -m venv venv
```

### Step 5: Activate Virtual Environment

```bash
source venv/bin/activate
```

### Step 6: Upgrade pip

```bash
pip install --upgrade pip
```

### Step 7: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 8: Grant Camera Permissions

1. Go to **System Preferences** → **Security & Privacy** → **Camera**
2. Enable camera access for **Terminal** or your IDE

### Step 9: Verify Installation

```bash
python verify_system.py
```

### Step 10: Run Application

```bash
python main.py
```

---

## Linux Installation

### Ubuntu/Debian

#### Step 1: Update System

```bash
sudo apt update
sudo apt upgrade
```

#### Step 2: Install Python and Dependencies

```bash
sudo apt install python3.11 python3.11-venv python3-pip
sudo apt install libgl1-mesa-glx libglib2.0-0
```

#### Step 3: Navigate to Project Directory

```bash
cd ~/Phenotype
```

#### Step 4: Create Virtual Environment

```bash
python3.11 -m venv venv
```

#### Step 5: Activate Virtual Environment

```bash
source venv/bin/activate
```

#### Step 6: Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

#### Step 7: Add User to Video Group (for camera access)

```bash
sudo usermod -a -G video $USER
```

Log out and log back in for changes to take effect.

#### Step 8: Verify Installation

```bash
python verify_system.py
```

#### Step 9: Run Application

```bash
python main.py
```

### Fedora/RHEL

```bash
sudo dnf install python3.11 python3-pip
sudo dnf install mesa-libGL
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

### Arch Linux

```bash
sudo pacman -S python python-pip
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

---

## Windows Installation

### Step 1: Install Python

1. Download Python 3.11 from [python.org](https://www.python.org/downloads/)
2. Run installer
3. **Important**: Check "Add Python to PATH"
4. Click "Install Now"

### Step 2: Open Command Prompt

Press `Win + R`, type `cmd`, press Enter

### Step 3: Navigate to Project Directory

```cmd
cd C:\Users\YourUsername\Desktop\Phenotype
```

### Step 4: Create Virtual Environment

```cmd
python -m venv venv
```

### Step 5: Activate Virtual Environment

```cmd
venv\Scripts\activate
```

### Step 6: Upgrade pip

```cmd
python -m pip install --upgrade pip
```

### Step 7: Install Dependencies

```cmd
pip install -r requirements.txt
```

### Step 8: Grant Camera Permissions

1. Go to **Settings** → **Privacy** → **Camera**
2. Enable "Allow apps to access your camera"
3. Enable for Python

### Step 9: Verify Installation

```cmd
python verify_system.py
```

### Step 10: Run Application

```cmd
python main.py
```

---

## Verification

### Run System Verification Script

```bash
python verify_system.py
```

Expected output:
```
✅ PASS - Python Version
✅ PASS - Dependencies
✅ PASS - Project Files
✅ PASS - Data File
✅ PASS - Camera Access

🎉 All checks passed! System is ready.
```

### Manual Verification

#### Check Python Version
```bash
python --version
```

#### Check Installed Packages
```bash
pip list
```

Should show:
- opencv-python
- mediapipe
- numpy
- scipy

#### Test Camera
```bash
python -c "import cv2; cap = cv2.VideoCapture(0); print('Camera OK' if cap.isOpened() else 'Camera FAIL'); cap.release()"
```

---

## Running the Application

### Standard Launch

```bash
python main.py
```

### With Virtual Environment

```bash
# Activate venv first
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Then run
python main.py
```

### Quick Start Script (macOS/Linux only)

```bash
./quickstart.sh
```

### Controls

- **q** - Quit application
- **ESC** - Alternative quit (if configured)

---

## Troubleshooting Installation

### Issue: "python: command not found"

**Solution**: Use `python3` instead of `python`

```bash
python3 main.py
```

### Issue: "pip: command not found"

**Solution**: Use `python -m pip` instead

```bash
python -m pip install -r requirements.txt
```

### Issue: "Permission denied" on macOS/Linux

**Solution**: Don't use sudo with pip in venv. If outside venv:

```bash
pip install --user -r requirements.txt
```

### Issue: MediaPipe installation fails on Apple Silicon

**Solution**: Install Rosetta 2

```bash
softwareupdate --install-rosetta
```

### Issue: OpenCV import error on Linux

**Solution**: Install system dependencies

```bash
sudo apt install libgl1-mesa-glx libglib2.0-0
```

### Issue: Camera not accessible

**macOS**: Grant camera permissions in System Preferences  
**Linux**: Add user to video group  
**Windows**: Enable camera in Privacy settings

### Issue: "No module named 'cv2'"

**Solution**: Reinstall opencv-python

```bash
pip uninstall opencv-python
pip install opencv-python
```

### Issue: Virtual environment activation fails

**Windows PowerShell**: Enable script execution

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

## Advanced Deployment

### Docker Deployment

#### Create Dockerfile

```dockerfile
FROM python:3.11-slim

# Install system dependencies
RUN apt-get update && apt-get install -y \
    libgl1-mesa-glx \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Run application
CMD ["python", "main.py"]
```

#### Build and Run

```bash
docker build -t phenotype-scanner .
docker run --rm -it --device=/dev/video0 phenotype-scanner
```

### PyInstaller Executable

#### Install PyInstaller

```bash
pip install pyinstaller
```

#### Create Executable

```bash
pyinstaller --onefile --windowed \
    --add-data "phenotype_data.json:." \
    --name "PhenotypeScanner" \
    main.py
```

#### Run Executable

```bash
./dist/PhenotypeScanner  # macOS/Linux
dist\PhenotypeScanner.exe  # Windows
```

### Web Server Deployment

#### Install Flask

```bash
pip install flask
```

#### Create web_server.py

```python
from flask import Flask, render_template, Response
import cv2
from main import PhenotypeBioScanner

app = Flask(__name__)
scanner = PhenotypeBioScanner()

def generate_frames():
    while True:
        success, frame, fps = scanner.camera.read_frame()
        if not success:
            break
        
        # Process frame
        landmarks = scanner.face_tracker.process_frame(frame)
        if landmarks:
            landmarks_coords = scanner.face_tracker.get_landmark_coords(
                landmarks, frame.shape
            )
            scanner.current_traits = scanner.trait_extractor.extract_all_traits(
                landmarks_coords, frame
            )
            scanner.current_probabilities = scanner.probability_engine.calculate_probabilities(
                scanner.current_traits
            )
        
        frame = scanner.hud_renderer.render_frame(
            frame, landmarks_coords if landmarks else None,
            scanner.current_traits, scanner.current_probabilities, fps
        )
        frame = scanner.disclaimer.render(frame)
        
        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()
        
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
```

#### Run Web Server

```bash
python web_server.py
```

Access at: `http://localhost:5000`

### Raspberry Pi Deployment

#### Requirements
- Raspberry Pi 4 (4GB+ RAM recommended)
- Raspberry Pi Camera Module or USB webcam
- Raspberry Pi OS (64-bit)

#### Installation

```bash
# Update system
sudo apt update && sudo apt upgrade

# Install dependencies
sudo apt install python3-pip python3-venv
sudo apt install libatlas-base-dev libhdf5-dev

# Create venv and install
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run
python main.py
```

---

## Performance Optimization

### For Low-End Hardware

Edit `camera_feed.py`:
```python
self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
```

Edit `main.py`:
```python
self.camera = CameraFeed(camera_id=0, target_fps=20)
```

### For High-End Hardware

Edit `camera_feed.py`:
```python
self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1920)
self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 1080)
```

Edit `main.py`:
```python
self.camera = CameraFeed(camera_id=0, target_fps=60)
```

---

## Uninstallation

### Remove Virtual Environment

```bash
# Deactivate first
deactivate

# Remove directory
rm -rf venv  # macOS/Linux
rmdir /s venv  # Windows
```

### Remove Application

```bash
cd ..
rm -rf Phenotype  # macOS/Linux
rmdir /s Phenotype  # Windows
```

---

## Getting Help

1. Run verification script: `python verify_system.py`
2. Check TROUBLESHOOTING.md
3. Review error messages carefully
4. Ensure all dependencies are installed
5. Verify camera permissions

---

## Quick Reference

### Installation Commands

**macOS/Linux**:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

**Windows**:
```cmd
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

### One-Line Install (macOS/Linux)

```bash
./quickstart.sh
```

---

**Installation complete! Run `python main.py` to start the Phenotype Bio-Scanner.**
