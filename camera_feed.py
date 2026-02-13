"""
Camera feed module for webcam initialization and frame capture.
"""
import cv2
import time


class CameraFeed:
    """Handles webcam initialization, frame capture, and FPS control."""
    
    def __init__(self, camera_id=0, target_fps=30):
        """
        Initialize camera feed.
        
        Args:
            camera_id: Camera device index
            target_fps: Target frames per second
        """
        self.cap = cv2.VideoCapture(camera_id)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
        self.cap.set(cv2.CAP_PROP_FPS, target_fps)
        
        self.target_fps = target_fps
        self.frame_time = 1.0 / target_fps
        self.last_frame_time = time.time()
        self.fps = 0
        
    def read_frame(self):
        """
        Read frame from camera with FPS tracking.
        
        Returns:
            tuple: (success, frame, fps)
        """
        success, frame = self.cap.read()
        
        # Calculate FPS
        current_time = time.time()
        self.fps = 1.0 / (current_time - self.last_frame_time + 1e-6)
        self.last_frame_time = current_time
        
        return success, frame, self.fps
    
    def release(self):
        """Release camera resources."""
        self.cap.release()
