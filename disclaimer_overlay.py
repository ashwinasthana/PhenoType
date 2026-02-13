"""
Disclaimer overlay for ethical use messaging.
"""
import cv2


class DisclaimerOverlay:
    """Renders persistent ethical disclaimer on screen."""
    
    def __init__(self):
        """Initialize disclaimer overlay."""
        self.disclaimer_text = [
            "Visual phenotype probability estimate only. Not a genetic or ancestry test.",
            "PhenoType — Developed by Ashwin Asthana"
        ]
        self.color = (0, 200, 255)  # Orange warning color
    
    def render(self, frame):
        """
        Render disclaimer text at bottom of frame.
        
        Args:
            frame: BGR image frame
            
        Returns:
            frame: Frame with disclaimer overlay
        """
        h, w = frame.shape[:2]
        
        # Semi-transparent background bar
        overlay = frame.copy()
        bar_height = 60
        cv2.rectangle(overlay, (0, h - bar_height), (w, h), (0, 0, 0), -1)
        cv2.addWeighted(overlay, 0.6, frame, 0.4, 0, frame)
        
        # Render disclaimer lines
        y_start = h - bar_height + 15
        for i, line in enumerate(self.disclaimer_text):
            text_size = cv2.getTextSize(line, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1)[0]
            text_x = (w - text_size[0]) // 2
            text_y = y_start + i * 25
            
            cv2.putText(frame, line, (text_x, text_y),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, self.color, 1, cv2.LINE_AA)
        
        return frame
