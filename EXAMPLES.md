# Usage Examples and Customization Guide

## Basic Usage

### Running the Application

```bash
# Standard launch
python main.py

# With virtual environment
source venv/bin/activate
python main.py

# Quick start script
./quickstart.sh
```

---

## Customization Examples

### 1. Change Camera Source

```python
# main.py - Line 15
# Use external USB camera
self.camera = CameraFeed(camera_id=1, target_fps=30)

# Use IP camera
import cv2
cap = cv2.VideoCapture('http://192.168.1.100:8080/video')
```

### 2. Adjust Performance Settings

```python
# camera_feed.py - Lines 18-20
# Lower resolution for better performance
self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
self.cap.set(cv2.CAP_PROP_FPS, 20)
```

### 3. Modify HUD Colors

```python
# hud_renderer.py - Lines 17-20
# Green matrix theme
self.primary_color = (0, 255, 0)      # Green
self.secondary_color = (0, 200, 0)    # Dark green
self.accent_color = (0, 255, 100)     # Light green
self.text_color = (200, 255, 200)     # Pale green
```

### 4. Add Custom Region

```json
// phenotype_data.json
{
  "Custom Region": {
    "skin_tone": ["medium", "tan"],
    "eye_colors": ["brown", "hazel"],
    "nose_width_ratio": [0.28, 0.36],
    "nose_length_ratio": [0.45, 0.55],
    "lip_fullness": [0.35, 0.48],
    "face_shape": ["oval", "round"]
  }
}
```

### 5. Adjust Trait Detection Sensitivity

```python
# trait_extractor.py - Lines 145-165
# More sensitive eye color detection
if v < 100:  # Changed from 80
    return "dark"
elif s < 40:  # Changed from 50
    if v > 140:  # Changed from 150
        return "blue"
```

### 6. Change Probability Weights

```python
# probability_engine.py - Lines 38-70
# Emphasize eye color more
if traits['eye_color'] in region_data['eye_colors']:
    score += 3.0  # Changed from 1.5
weight_sum += 3.0
```

### 7. Disable Specific HUD Elements

```python
# hud_renderer.py - render_frame() method
# Comment out elements you don't want
# self._render_wireframe(overlay, landmarks_coords)  # Disabled
self._render_bbox(overlay, bbox)
self._render_reticle(overlay, bbox)
# self._render_scan_line(overlay, bbox)  # Disabled
```

### 8. Add Sound Effects

```python
# Install pygame
# pip install pygame

# main.py - Add to __init__
import pygame
pygame.mixer.init()
self.scan_sound = pygame.mixer.Sound('scan.wav')

# Play on face detection
if landmarks:
    self.scan_sound.play()
```

### 9. Save Screenshots

```python
# main.py - Add to run() loop
# Press 's' to save screenshot
key = cv2.waitKey(1) & 0xFF
if key == ord('s'):
    cv2.imwrite(f'screenshot_{time.time()}.png', frame)
    print("Screenshot saved!")
elif key == ord('q'):
    break
```

### 10. Export Trait Data

```python
# main.py - Add method to PhenotypeBioScanner
import json
from datetime import datetime

def export_data(self):
    """Export current traits and probabilities to JSON."""
    data = {
        'timestamp': datetime.now().isoformat(),
        'traits': self.current_traits,
        'probabilities': self.current_probabilities
    }
    
    filename = f'phenotype_data_{int(time.time())}.json'
    with open(filename, 'w') as f:
        json.dump(data, f, indent=2)
    print(f"Data exported to {filename}")

# Call with 'e' key
if key == ord('e'):
    scanner.export_data()
```

---

## Advanced Customization

### 1. Add New Phenotype Trait

```python
# trait_extractor.py - Add to TraitExtractor class

# Define landmark indices
EYEBROW_LEFT = [70, 63, 105, 66, 107]
EYEBROW_RIGHT = [336, 296, 334, 293, 300]

def _calculate_eyebrow_thickness(self, landmarks):
    """Calculate eyebrow thickness ratio."""
    # Get eyebrow points
    left_brow = [landmarks[i][:2] for i in self.EYEBROW_LEFT]
    
    # Calculate vertical thickness
    top = np.array(left_brow[0])
    bottom = np.array(left_brow[2])
    thickness = np.linalg.norm(bottom - top)
    
    # Normalize by face height
    forehead = np.array(landmarks[10][:2])
    chin = np.array(landmarks[152][:2])
    face_height = np.linalg.norm(chin - forehead)
    
    return thickness / (face_height + 1e-6)

# Add to extract_all_traits()
traits['eyebrow_thickness'] = self._calculate_eyebrow_thickness(landmarks)
```

### 2. Implement Trait Smoothing

```python
# main.py - Add to PhenotypeBioScanner class
from collections import deque

def __init__(self):
    # ... existing code ...
    self.trait_history = deque(maxlen=10)  # Keep last 10 frames

def run(self):
    # ... in main loop after trait extraction ...
    if landmarks:
        traits = self.trait_extractor.extract_all_traits(
            landmarks_coords, frame
        )
        
        # Add to history
        self.trait_history.append(traits)
        
        # Calculate smoothed traits
        self.current_traits = self._smooth_traits()

def _smooth_traits(self):
    """Average traits over recent frames."""
    if not self.trait_history:
        return {}
    
    smoothed = {}
    numeric_keys = ['nose_width_ratio', 'nose_length_ratio', 
                    'lip_fullness', 'eye_aspect_ratio']
    
    for key in numeric_keys:
        values = [t[key] for t in self.trait_history if key in t]
        smoothed[key] = np.mean(values) if values else 0
    
    # Use most recent for categorical traits
    latest = self.trait_history[-1]
    smoothed['eye_color'] = latest.get('eye_color', 'brown')
    smoothed['skin_tone'] = latest.get('skin_tone', 'medium')
    smoothed['face_shape'] = latest.get('face_shape', 'oval')
    
    return smoothed
```

### 3. Add Confidence Scores

```python
# probability_engine.py - Modify calculate_probabilities()

def calculate_probabilities(self, traits):
    """Calculate probabilities with confidence scores."""
    scores = {}
    confidences = {}
    
    for region, region_data in self.dataset.items():
        score = 0
        weight_sum = 0
        matches = 0
        total_checks = 6
        
        # ... existing scoring code ...
        # Track matches
        if traits['skin_tone'] in region_data['skin_tone']:
            matches += 1
        if traits['eye_color'] in region_data['eye_colors']:
            matches += 1
        # ... etc ...
        
        scores[region] = score / weight_sum if weight_sum > 0 else 0
        confidences[region] = (matches / total_checks) * 100
    
    # ... existing probability calculation ...
    
    return {
        'probabilities': prob_dict,
        'confidences': confidences
    }
```

### 4. Multi-Face Support

```python
# face_mesh_tracker.py - Modify __init__
self.face_mesh = self.mp_face_mesh.FaceMesh(
    max_num_faces=3,  # Track up to 3 faces
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

# Modify process_frame() to return list
def process_frame(self, frame):
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = self.face_mesh.process(rgb_frame)
    
    if results.multi_face_landmarks:
        return results.multi_face_landmarks  # Return all faces
    return []

# main.py - Update to handle multiple faces
landmarks_list = self.face_tracker.process_frame(frame)

for landmarks in landmarks_list:
    landmarks_coords = self.face_tracker.get_landmark_coords(
        landmarks, frame.shape
    )
    # Process each face...
```

### 5. Add Recording Capability

```python
# main.py - Add to PhenotypeBioScanner class

def __init__(self):
    # ... existing code ...
    self.recording = False
    self.video_writer = None

def start_recording(self, filename='output.mp4'):
    """Start recording video output."""
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    self.video_writer = cv2.VideoWriter(
        filename, fourcc, 30.0, (1280, 720)
    )
    self.recording = True
    print(f"Recording started: {filename}")

def stop_recording(self):
    """Stop recording video."""
    if self.video_writer:
        self.video_writer.release()
        self.recording = False
        print("Recording stopped")

# In run() loop, after rendering
if self.recording and self.video_writer:
    self.video_writer.write(frame)

# Add key bindings
if key == ord('r'):
    if not self.recording:
        scanner.start_recording()
    else:
        scanner.stop_recording()
```

### 6. Create Comparison Mode

```python
# main.py - Add comparison feature

def __init__(self):
    # ... existing code ...
    self.reference_traits = None
    self.comparison_mode = False

def capture_reference(self):
    """Capture current traits as reference."""
    self.reference_traits = self.current_traits.copy()
    print("Reference captured!")

def compare_traits(self):
    """Compare current traits with reference."""
    if not self.reference_traits:
        return {}
    
    differences = {}
    for key in self.current_traits:
        if isinstance(self.current_traits[key], (int, float)):
            diff = abs(self.current_traits[key] - 
                      self.reference_traits.get(key, 0))
            differences[key] = diff
    
    return differences

# Add key binding
if key == ord('c'):
    scanner.capture_reference()
    scanner.comparison_mode = True
```

### 7. Implement Calibration Mode

```python
# Create new file: calibration.py

class Calibrator:
    """Calibration system for personalized trait detection."""
    
    def __init__(self):
        self.calibration_data = {}
    
    def calibrate_skin_tone(self, frame, landmarks):
        """Calibrate skin tone detection for current lighting."""
        # Sample multiple face regions
        samples = []
        sample_points = [205, 425, 50, 280]  # Cheeks and forehead
        
        for idx in sample_points:
            pt = landmarks[idx][:2]
            x, y = int(pt[0]), int(pt[1])
            region = frame[y-5:y+5, x-5:x+5]
            avg_color = np.mean(region, axis=(0, 1))
            samples.append(avg_color)
        
        # Store calibration
        self.calibration_data['skin_reference'] = np.mean(samples, axis=0)
        print("Skin tone calibrated!")
    
    def apply_calibration(self, detected_tone, frame):
        """Apply calibration to improve accuracy."""
        if 'skin_reference' not in self.calibration_data:
            return detected_tone
        
        # Adjust detection based on calibration
        # ... custom logic ...
        return detected_tone
```

---

## Integration Examples

### 1. Flask Web Server

```python
# web_server.py
from flask import Flask, Response, render_template
import cv2

app = Flask(__name__)
scanner = PhenotypeBioScanner()

def generate_frames():
    while True:
        success, frame, fps = scanner.camera.read_frame()
        if not success:
            break
        
        # Process frame
        # ... scanner logic ...
        
        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()
        
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
```

### 2. REST API

```python
# api_server.py
from fastapi import FastAPI, File, UploadFile
import cv2
import numpy as np

app = FastAPI()

@app.post("/analyze")
async def analyze_image(file: UploadFile = File(...)):
    """Analyze uploaded image for phenotype traits."""
    contents = await file.read()
    nparr = np.frombuffer(contents, np.uint8)
    frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    
    # Process frame
    tracker = FaceMeshTracker()
    extractor = TraitExtractor()
    engine = ProbabilityEngine()
    
    landmarks = tracker.process_frame(frame)
    if landmarks:
        coords = tracker.get_landmark_coords(landmarks, frame.shape)
        traits = extractor.extract_all_traits(coords, frame)
        probs = engine.calculate_probabilities(traits)
        
        return {
            "traits": traits,
            "probabilities": probs
        }
    
    return {"error": "No face detected"}
```

---

## Performance Tuning

### 1. Optimize for Low-End Hardware

```python
# main.py - Reduce processing frequency

def __init__(self):
    # ... existing code ...
    self.process_every_n_frames = 2  # Process every 2nd frame
    self.frame_counter = 0

def run(self):
    while True:
        success, frame, fps = self.camera.read_frame()
        
        self.frame_counter += 1
        
        # Only process every Nth frame
        if self.frame_counter % self.process_every_n_frames == 0:
            landmarks = self.face_tracker.process_frame(frame)
            # ... trait extraction ...
        
        # Always render (use cached data)
        frame = self.hud_renderer.render_frame(...)
```

### 2. GPU Acceleration

```python
# Install opencv-contrib-python with CUDA support
# pip install opencv-contrib-python

# camera_feed.py - Enable GPU
import cv2

# Check CUDA availability
if cv2.cuda.getCudaEnabledDeviceCount() > 0:
    print("CUDA available!")
    # Use GPU-accelerated functions
    gpu_frame = cv2.cuda_GpuMat()
    gpu_frame.upload(frame)
    # ... GPU operations ...
```

---

## Troubleshooting Customizations

### Debug Mode

```python
# main.py - Add debug flag

DEBUG = True

if DEBUG:
    print(f"Traits: {self.current_traits}")
    print(f"Probabilities: {self.current_probabilities}")
    print(f"FPS: {fps}")
    print(f"Landmarks detected: {len(landmarks_coords) if landmarks_coords else 0}")
```

### Validation Mode

```python
# Validate trait ranges
def validate_traits(traits):
    """Ensure traits are within expected ranges."""
    valid = True
    
    if not (0.15 < traits.get('nose_width_ratio', 0.3) < 0.55):
        print(f"Warning: Unusual nose width ratio: {traits['nose_width_ratio']}")
        valid = False
    
    # ... more validations ...
    
    return valid
```

---

These examples demonstrate the flexibility and extensibility of the Phenotype Bio-Scanner system. Customize as needed for your specific use case!
