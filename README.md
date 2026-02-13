# Real-Time Facial Phenotype Bio-Scanner with Holographic HUD
By Ashwin Asthana

A production-grade computer vision system that performs real-time facial phenotype analysis and displays results in a futuristic holographic biometric interface.

## ⚠️ Ethical Framework

**This system is a visual phenotype probability simulator based ONLY on observable facial traits.**

- **NOT** a genetic ancestry test
- **NOT** a DNA analysis tool
- **NOT** a race or ethnicity detector

All outputs are probabilistic estimates based on visual phenotype distributions. DNA testing is required for biological lineage analysis.

---

## 🎯 Features

- **Real-time face tracking** with 468-point MediaPipe Face Mesh
- **Phenotype trait extraction**: eye color, skin tone, face shape, nose ratios, lip fullness
- **Probabilistic geo-trait distribution** based on phenotype scoring
- **Enhanced holographic HUD** with professional typography and glass effects
- **Animated probability bars** with smooth interpolation
- **Event-driven sound design** for immersive feedback
- **PDF report generation** with automated interpretation
- **Status indicators** showing scan progress and stability
- **20+ FPS performance** on standard hardware
- **Modular architecture** for easy extension

---

## 🛠️ Installation

### Prerequisites

- Python 3.10 or higher
- Webcam
- macOS, Linux, or Windows

### Setup

1. **Clone or navigate to project directory**:
```bash
cd /Users/ashwinasthana/Desktop/Phenotype
```

2. **Create virtual environment** (recommended):
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

---

## 🚀 Usage

Run the application:

```bash
python main.py
```

**Controls**:
- Press `q` to quit
- Press `r` to generate PDF report

The system will:
1. Initialize webcam feed
2. Detect face and track 468 landmarks
3. Extract phenotype traits in real-time
4. Calculate geo-trait probability distribution
5. Render holographic HUD overlay
6. Display ethical disclaimer

---

## 📁 Project Structure

```
Phenotype/
├── main.py                    # Main application entry point
├── camera_feed.py             # Webcam capture and FPS control
├── face_mesh_tracker.py       # MediaPipe Face Mesh integration
├── trait_extractor.py         # Phenotype trait calculation
├── probability_engine.py      # Geo-trait probability scoring
├── hud_renderer.py            # Holographic HUD visualization
├── disclaimer_overlay.py      # Ethical disclaimer rendering
├── phenotype_data.json        # Phenotype distribution dataset
└── requirements.txt           # Python dependencies
```

---

## 🧬 Phenotype Traits Analyzed

### Geometric Traits
- **Nose Width Ratio**: Nose width / face width
- **Nose Length Ratio**: Nose length / face height
- **Lip Fullness**: Lip height / lip width
- **Eye Aspect Ratio**: Eye height / eye width
- **Face Shape**: Classified as oval, round, long, square, or heart

### Color Traits
- **Eye Color**: Detected from iris region (blue, green, hazel, brown, gray, dark)
- **Skin Tone**: Detected from cheek region (fair, light, medium, tan, brown, dark)

---

## 🎨 HUD Interface Elements

- **Face Wireframe Mesh**: Real-time 468-point landmark overlay
- **Bounding Box**: Corner brackets around detected face
- **Rotating Reticle**: Animated circular scanner
- **Scan Line**: Sweeping horizontal line with glow effect
- **Landmark Nodes**: Blinking key feature points
- **Trait Panel**: Left panel showing extracted measurements
- **Probability Panel**: Right panel with bar graph visualization
- **FPS Counter**: Real-time performance monitoring
- **Disclaimer Bar**: Persistent ethical use message

---

## 🔧 Configuration

### Adjust Camera Settings

Edit `main.py`:
```python
self.camera = CameraFeed(camera_id=0, target_fps=30)
```

- `camera_id`: Change to 1, 2, etc. for external cameras
- `target_fps`: Adjust frame rate (20-60)

### Modify Phenotype Dataset

Edit `phenotype_data.json` to add/modify regional profiles:
```json
{
  "Region Name": {
    "skin_tone": ["fair", "light"],
    "eye_colors": ["blue", "green"],
    "nose_width_ratio": [0.24, 0.30],
    "nose_length_ratio": [0.45, 0.52],
    "lip_fullness": [0.30, 0.42],
    "face_shape": ["oval", "long"]
  }
}
```

### Customize HUD Colors

Edit `hud_renderer.py`:
```python
self.primary_color = (255, 200, 0)    # Cyan (BGR)
self.secondary_color = (255, 150, 0)  # Light blue
self.accent_color = (0, 255, 255)     # Yellow
```

---

## 🚀 Future Enhancements

### Advanced Features
- **3D Head Reconstruction**: Full volumetric face model
- **Depth Camera Support**: Intel RealSense, Azure Kinect integration
- **Thermal Vision**: IR camera fusion for vascular patterns
- **Voice Biometric Fusion**: Multi-modal trait analysis
- **Hair Texture Analysis**: Additional phenotype dimension
- **Age Estimation**: Temporal trait modeling

### Performance Optimizations
- **GPU Acceleration**: CUDA/OpenCL for landmark processing
- **Model Quantization**: Faster inference on edge devices
- **Multi-threading**: Parallel trait extraction pipeline

### UI Enhancements
- **AR Overlay**: Mobile AR integration
- **3D Hologram Projection**: Volumetric display support
- **Sound Effects**: Sci-fi scanner audio feedback
- **Export Reports**: PDF/JSON trait summaries

---

## 📊 Performance Benchmarks

Tested on MacBook Pro M1:
- **FPS**: 28-32 (1280x720)
- **Latency**: <35ms per frame
- **CPU Usage**: 40-60%
- **Memory**: ~200MB

---

## 🔬 Technical Details

### Landmark Indices Used

- **Eyes**: 33, 133, 160, 159, 158, 157, 173 (left), 362, 263, 385, 386, 387, 388, 398 (right)
- **Iris**: 474-477 (left), 469-472 (right)
- **Nose**: 6, 168 (bridge), 4 (tip), 98 (left), 327 (right)
- **Lips**: 61 (left), 291 (right), 13, 14 (vertical)
- **Face Oval**: 36 perimeter landmarks
- **Cheeks**: 205 (left), 425 (right)

### Probability Scoring Algorithm

Weighted trait matching:
- Skin tone: 2.0
- Eye color: 1.5
- Nose width: 1.0
- Nose length: 0.8
- Lip fullness: 1.0
- Face shape: 0.7

Scores normalized using softmax with temperature scaling (T=5).

---

## 📝 License

This project is for educational and research purposes. Ensure ethical use and compliance with local privacy regulations when deploying.

---

## 🤝 Contributing

Contributions welcome! Areas for improvement:
- Additional phenotype traits
- Expanded regional datasets
- Performance optimizations
- UI/UX enhancements

---

## 📧 Support

For issues or questions, please review the code documentation and ensure all dependencies are correctly installed.

---

**Remember**: This is a visual phenotype simulator, not a genetic test. Always use responsibly and ethically.
Made by Ashwin Asthana
