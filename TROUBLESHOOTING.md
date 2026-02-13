# Troubleshooting Guide

## Common Issues and Solutions

### 1. Camera Not Detected

**Error**: `Failed to read frame from camera`

**Solutions**:
- Check if webcam is connected and not in use by another application
- Try different camera ID in `main.py`:
  ```python
  self.camera = CameraFeed(camera_id=1, target_fps=30)  # Try 1, 2, etc.
  ```
- Grant camera permissions to Terminal/IDE
- On macOS: System Preferences → Security & Privacy → Camera

### 2. Low FPS Performance

**Symptoms**: FPS below 20, laggy interface

**Solutions**:
- Reduce camera resolution in `camera_feed.py`:
  ```python
  self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
  self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
  ```
- Lower target FPS:
  ```python
  self.camera = CameraFeed(camera_id=0, target_fps=20)
  ```
- Close other applications using camera/CPU
- Disable some HUD elements in `hud_renderer.py`

### 3. MediaPipe Installation Issues

**Error**: `No module named 'mediapipe'`

**Solutions**:
- Ensure you're in virtual environment:
  ```bash
  source venv/bin/activate
  ```
- Reinstall MediaPipe:
  ```bash
  pip install --upgrade mediapipe
  ```
- On Apple Silicon Macs, ensure Rosetta is installed:
  ```bash
  softwareupdate --install-rosetta
  ```

### 4. Face Not Detected

**Symptoms**: No wireframe overlay appears

**Solutions**:
- Ensure good lighting conditions
- Face camera directly
- Move closer to camera (1-3 feet optimal)
- Adjust MediaPipe confidence in `face_mesh_tracker.py`:
  ```python
  min_detection_confidence=0.3,  # Lower threshold
  min_tracking_confidence=0.3
  ```

### 5. OpenCV Window Issues

**Error**: Window doesn't appear or crashes

**Solutions**:
- On macOS, ensure XQuartz is not interfering
- Try different OpenCV backend:
  ```bash
  pip uninstall opencv-python
  pip install opencv-python-headless
  pip install opencv-python  # Reinstall
  ```
- Check display environment variables

### 6. Inaccurate Trait Detection

**Symptoms**: Wrong eye color, skin tone, etc.

**Solutions**:
- Improve lighting (avoid backlighting)
- Adjust HSV thresholds in `trait_extractor.py`
- Calibrate for your specific camera's color profile
- Increase sampling region size

### 7. Import Errors

**Error**: `ModuleNotFoundError`

**Solutions**:
- Verify all files are in same directory
- Check Python path:
  ```bash
  python -c "import sys; print(sys.path)"
  ```
- Reinstall all dependencies:
  ```bash
  pip install -r requirements.txt --force-reinstall
  ```

### 8. JSON Loading Error

**Error**: `FileNotFoundError: phenotype_data.json`

**Solutions**:
- Ensure `phenotype_data.json` is in project root
- Check file permissions:
  ```bash
  ls -la phenotype_data.json
  ```
- Verify JSON syntax is valid:
  ```bash
  python -m json.tool phenotype_data.json
  ```

### 9. Memory Issues

**Symptoms**: System slowdown, high memory usage

**Solutions**:
- Reduce landmark rendering in `hud_renderer.py`
- Implement frame skipping for trait extraction
- Clear landmark cache periodically
- Reduce overlay complexity

### 10. Permission Denied Errors

**Error**: `PermissionError` when accessing camera

**Solutions**:
- Run with appropriate permissions
- On Linux, add user to video group:
  ```bash
  sudo usermod -a -G video $USER
  ```
- Check camera device permissions:
  ```bash
  ls -l /dev/video*
  ```

---

## Performance Optimization Tips

1. **Reduce HUD Complexity**:
   - Comment out `_render_wireframe()` for +5 FPS
   - Reduce landmark node count
   - Simplify probability bars

2. **Optimize Trait Extraction**:
   - Extract traits every N frames instead of every frame
   - Cache stable traits (face shape, etc.)
   - Use vectorized NumPy operations

3. **Camera Settings**:
   - Lower resolution = higher FPS
   - Disable auto-focus if available
   - Use hardware encoding if supported

4. **Code Profiling**:
   ```python
   import cProfile
   cProfile.run('scanner.run()')
   ```

---

## Debug Mode

Add debug output to `main.py`:

```python
# After trait extraction
print(f"Traits: {self.current_traits}")
print(f"Probabilities: {self.current_probabilities}")
```

Enable MediaPipe debug visualization:

```python
# In face_mesh_tracker.py
mp.solutions.drawing_utils.draw_landmarks(
    frame, landmarks, self.mp_face_mesh.FACEMESH_TESSELATION
)
```

---

## System Requirements

**Minimum**:
- Python 3.10+
- 4GB RAM
- Webcam (720p)
- Dual-core CPU

**Recommended**:
- Python 3.11+
- 8GB RAM
- Webcam (1080p)
- Quad-core CPU
- Dedicated GPU (optional)

---

## Getting Help

1. Check this troubleshooting guide
2. Review code comments and docstrings
3. Verify all dependencies are installed
4. Test with different lighting/camera angles
5. Check system resource usage

---

## Known Limitations

- Single face tracking only
- Requires frontal face view
- Lighting dependent
- Camera quality affects accuracy
- Not suitable for profile views
- Requires visible facial features
