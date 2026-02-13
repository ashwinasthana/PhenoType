"""
Phenotype trait extraction from facial landmarks.
"""
import numpy as np
import cv2


class TraitExtractor:
    """Extracts measurable phenotype traits from facial landmarks."""
    
    # Key landmark indices for MediaPipe Face Mesh
    LEFT_EYE_INDICES = [33, 133, 160, 159, 158, 157, 173]
    RIGHT_EYE_INDICES = [362, 263, 385, 386, 387, 388, 398]
    LEFT_IRIS_INDICES = [474, 475, 476, 477]
    RIGHT_IRIS_INDICES = [469, 470, 471, 472]
    NOSE_BRIDGE = [6, 168]
    NOSE_TIP = [4]
    NOSE_LEFT = [98]
    NOSE_RIGHT = [327]
    UPPER_LIP = [13, 14]
    LOWER_LIP = [13, 14]
    LIP_LEFT = [61]
    LIP_RIGHT = [291]
    FACE_OVAL = [10, 338, 297, 332, 284, 251, 389, 356, 454, 323, 361, 288, 397, 365, 379, 378, 400, 377, 152, 148, 176, 149, 150, 136, 172, 58, 132, 93, 234, 127, 162, 21, 54, 103, 67, 109]
    CHEEK_LEFT = [205]
    CHEEK_RIGHT = [425]
    
    def __init__(self):
        """Initialize trait extractor."""
        pass
    
    def extract_all_traits(self, landmarks, frame):
        """
        Extract all phenotype traits from landmarks.
        
        Args:
            landmarks: List of (x, y, z) landmark coordinates
            frame: BGR image frame
            
        Returns:
            dict: Extracted trait measurements
        """
        traits = {}
        
        # Extract geometric traits
        traits['nose_width_ratio'] = self._calculate_nose_width_ratio(landmarks)
        traits['nose_length_ratio'] = self._calculate_nose_length_ratio(landmarks)
        traits['lip_fullness'] = self._calculate_lip_fullness(landmarks)
        traits['eye_aspect_ratio'] = self._calculate_eye_aspect_ratio(landmarks)
        traits['face_shape'] = self._classify_face_shape(landmarks)
        
        # Extract color traits
        traits['eye_color'] = self._detect_eye_color(landmarks, frame)
        traits['skin_tone'] = self._detect_skin_tone(landmarks, frame)
        
        return traits
    
    def _calculate_nose_width_ratio(self, landmarks):
        """Calculate nose width relative to face width."""
        nose_left = np.array(landmarks[self.NOSE_LEFT[0]][:2])
        nose_right = np.array(landmarks[self.NOSE_RIGHT[0]][:2])
        nose_width = np.linalg.norm(nose_right - nose_left)
        
        # Face width at nose level
        face_left = np.array(landmarks[234][:2])
        face_right = np.array(landmarks[454][:2])
        face_width = np.linalg.norm(face_right - face_left)
        
        return nose_width / (face_width + 1e-6)
    
    def _calculate_nose_length_ratio(self, landmarks):
        """Calculate nose length relative to face height."""
        nose_bridge = np.array(landmarks[self.NOSE_BRIDGE[0]][:2])
        nose_tip = np.array(landmarks[self.NOSE_TIP[0]][:2])
        nose_length = np.linalg.norm(nose_tip - nose_bridge)
        
        # Face height
        forehead = np.array(landmarks[10][:2])
        chin = np.array(landmarks[152][:2])
        face_height = np.linalg.norm(chin - forehead)
        
        return nose_length / (face_height + 1e-6)
    
    def _calculate_lip_fullness(self, landmarks):
        """Calculate lip fullness ratio."""
        lip_left = np.array(landmarks[self.LIP_LEFT[0]][:2])
        lip_right = np.array(landmarks[self.LIP_RIGHT[0]][:2])
        lip_width = np.linalg.norm(lip_right - lip_left)
        
        # Vertical lip height (upper to lower)
        upper_lip = np.array(landmarks[13][:2])
        lower_lip = np.array(landmarks[14][:2])
        lip_height = np.linalg.norm(lower_lip - upper_lip)
        
        return lip_height / (lip_width + 1e-6)
    
    def _calculate_eye_aspect_ratio(self, landmarks):
        """Calculate eye aspect ratio (height/width)."""
        # Left eye
        left_eye_pts = [landmarks[i][:2] for i in self.LEFT_EYE_INDICES]
        left_eye_width = np.linalg.norm(np.array(left_eye_pts[0]) - np.array(left_eye_pts[3]))
        left_eye_height = np.linalg.norm(np.array(left_eye_pts[1]) - np.array(left_eye_pts[5]))
        
        return left_eye_height / (left_eye_width + 1e-6)
    
    def _classify_face_shape(self, landmarks):
        """Classify face shape based on ratios."""
        # Face dimensions
        forehead = np.array(landmarks[10][:2])
        chin = np.array(landmarks[152][:2])
        face_height = np.linalg.norm(chin - forehead)
        
        face_left = np.array(landmarks[234][:2])
        face_right = np.array(landmarks[454][:2])
        face_width = np.linalg.norm(face_right - face_left)
        
        ratio = face_height / (face_width + 1e-6)
        
        if ratio > 1.4:
            return "long"
        elif ratio > 1.2:
            return "oval"
        elif ratio > 1.0:
            return "round"
        elif ratio > 0.9:
            return "square"
        else:
            return "heart"
    
    def _detect_eye_color(self, landmarks, frame):
        """Detect eye color from iris region."""
        try:
            # Sample left iris
            iris_pts = [landmarks[i][:2] for i in self.LEFT_IRIS_INDICES]
            iris_center = np.mean(iris_pts, axis=0).astype(int)
            
            # Sample small region around iris center
            x, y = iris_center
            if 5 < x < frame.shape[1] - 5 and 5 < y < frame.shape[0] - 5:
                iris_region = frame[y-3:y+3, x-3:x+3]
                avg_color = np.mean(iris_region, axis=(0, 1))
                
                # Convert to HSV for better color classification
                hsv_color = cv2.cvtColor(np.uint8([[avg_color]]), cv2.COLOR_BGR2HSV)[0][0]
                h, s, v = hsv_color
                
                # Classify based on HSV
                if v < 80:
                    return "dark"
                elif s < 50:
                    if v > 150:
                        return "blue"
                    else:
                        return "gray"
                elif h < 20 or h > 160:
                    return "brown"
                elif h < 40:
                    return "hazel"
                elif h < 80:
                    return "green"
                else:
                    return "blue"
        except:
            pass
        
        return "brown"
    
    def _detect_skin_tone(self, landmarks, frame):
        """Detect skin tone from cheek region."""
        try:
            # Sample left cheek
            cheek_pt = landmarks[self.CHEEK_LEFT[0]][:2]
            x, y = int(cheek_pt[0]), int(cheek_pt[1])
            
            if 10 < x < frame.shape[1] - 10 and 10 < y < frame.shape[0] - 10:
                cheek_region = frame[y-8:y+8, x-8:x+8]
                avg_color = np.mean(cheek_region, axis=(0, 1))
                
                # Convert to HSV
                hsv_color = cv2.cvtColor(np.uint8([[avg_color]]), cv2.COLOR_BGR2HSV)[0][0]
                h, s, v = hsv_color
                
                # Classify skin tone by value (brightness)
                if v > 180:
                    return "fair"
                elif v > 140:
                    return "light"
                elif v > 100:
                    return "medium"
                elif v > 70:
                    return "tan"
                elif v > 50:
                    return "brown"
                else:
                    return "dark"
        except:
            pass
        
        return "medium"
