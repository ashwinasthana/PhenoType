"""
Face mesh tracking module using MediaPipe.
"""
import mediapipe as mp
import cv2
import numpy as np
import os


class FaceMeshTracker:
    """Tracks facial landmarks using MediaPipe Face Mesh."""
    
    def __init__(self):
        """Initialize MediaPipe Face Mesh with iris refinement."""
        model_path = os.path.join(os.path.dirname(__file__), 'face_landmarker.task')
        
        base_options = mp.tasks.BaseOptions(model_asset_path=model_path)
        options = mp.tasks.vision.FaceLandmarkerOptions(
            base_options=base_options,
            running_mode=mp.tasks.vision.RunningMode.IMAGE,
            num_faces=1,
            min_face_detection_confidence=0.5,
            min_face_presence_confidence=0.5,
            min_tracking_confidence=0.5
        )
        self.detector = mp.tasks.vision.FaceLandmarker.create_from_options(options)
        
    def process_frame(self, frame):
        """Process frame and extract facial landmarks."""
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
        detection_result = self.detector.detect(mp_image)
        
        if detection_result.face_landmarks:
            return detection_result.face_landmarks[0]
        return None
    
    def get_landmark_coords(self, landmarks, frame_shape):
        """Convert normalized landmarks to pixel coordinates."""
        h, w = frame_shape[:2]
        coords = []
        for lm in landmarks:
            coords.append((int(lm.x * w), int(lm.y * h), lm.z))
        return coords
    
    def close(self):
        """Release MediaPipe resources."""
        self.detector.close()
