"""
Holographic HUD renderer for biometric visualization.
"""
import cv2
import numpy as np
import time


class HUDRenderer:
    """Renders futuristic holographic biometric HUD interface."""
    
    def __init__(self):
        """Initialize HUD renderer with animation state."""
        self.scan_line_y = 0
        self.scan_direction = 1
        self.reticle_angle = 0
        self.frame_count = 0
        self.prob_bar_values = {}
        self.prob_bar_targets = {}
        
        # HUD colors (cyan/blue holographic theme)
        self.primary_color = (255, 200, 0)  # Cyan
        self.secondary_color = (255, 150, 0)  # Light blue
        self.accent_color = (0, 255, 255)  # Yellow
        self.text_color = (255, 255, 255)  # White
        
    def render_frame(self, frame, landmarks_coords, traits, probabilities, fps):
        """
        Render complete HUD overlay on frame.
        
        Args:
            frame: BGR image frame
            landmarks_coords: List of (x, y, z) landmark coordinates
            traits: Dictionary of extracted traits
            probabilities: Dictionary of regional probabilities
            fps: Current FPS
            
        Returns:
            frame: Frame with HUD overlay
        """
        overlay = frame.copy()
        h, w = frame.shape[:2]
        
        if landmarks_coords:
            # Get face bounding box
            bbox = self._get_face_bbox(landmarks_coords)
            
            # Render face wireframe mesh
            self._render_wireframe(overlay, landmarks_coords)
            
            # Render bounding box
            self._render_bbox(overlay, bbox)
            
            # Render rotating reticle
            self._render_reticle(overlay, bbox)
            
            # Render scan line
            self._render_scan_line(overlay, bbox)
            
            # Render landmark nodes
            self._render_landmark_nodes(overlay, landmarks_coords)
        
        # Render data panels
        self._render_trait_panel(overlay, traits, (20, 80))
        self._render_probability_panel(overlay, probabilities, (w - 350, 80))
        
        # Render FPS counter
        self._render_fps(overlay, fps, (20, 30))
        
        # Render header
        self._render_header(overlay, (w // 2, 30))
        
        # Update animation state
        self._update_animation()
        
        # Blend overlay with original frame
        result = cv2.addWeighted(frame, 0.3, overlay, 0.7, 0)
        
        return result
    
    def _get_face_bbox(self, landmarks):
        """Calculate face bounding box from landmarks."""
        xs = [lm[0] for lm in landmarks]
        ys = [lm[1] for lm in landmarks]
        x_min, x_max = min(xs), max(xs)
        y_min, y_max = min(ys), max(ys)
        
        # Add padding
        padding = 30
        return (x_min - padding, y_min - padding, x_max + padding, y_max + padding)
    
    def _render_wireframe(self, frame, landmarks):
        """Render facial wireframe mesh."""
        # Draw key connections for wireframe effect
        connections = [
            # Face oval
            (10, 338), (338, 297), (297, 332), (332, 284), (284, 251),
            (251, 389), (389, 356), (356, 454), (454, 323), (323, 361),
            (361, 288), (288, 397), (397, 365), (365, 379), (379, 378),
            (378, 400), (400, 377), (377, 152), (152, 148), (148, 176),
            (176, 149), (149, 150), (150, 136), (136, 172), (172, 58),
            (58, 132), (132, 93), (93, 234), (234, 127), (127, 162),
            (162, 21), (21, 54), (54, 103), (103, 67), (67, 109), (109, 10),
            # Eyes
            (33, 133), (133, 160), (160, 159), (159, 158), (158, 157),
            (157, 173), (173, 33),
            (362, 263), (263, 385), (385, 386), (386, 387), (387, 388),
            (388, 398), (398, 362),
            # Nose
            (168, 6), (6, 197), (197, 195), (195, 5),
            # Lips
            (61, 146), (146, 91), (91, 181), (181, 84), (84, 17),
            (17, 314), (314, 405), (405, 321), (321, 375), (375, 291),
        ]
        
        for start_idx, end_idx in connections:
            if start_idx < len(landmarks) and end_idx < len(landmarks):
                pt1 = landmarks[start_idx][:2]
                pt2 = landmarks[end_idx][:2]
                cv2.line(frame, pt1, pt2, self.primary_color, 1, cv2.LINE_AA)
    
    def _render_bbox(self, frame, bbox):
        """Render holographic bounding box."""
        x1, y1, x2, y2 = bbox
        corner_len = 30
        
        # Draw corner brackets
        corners = [
            # Top-left
            [(x1, y1 + corner_len), (x1, y1), (x1 + corner_len, y1)],
            # Top-right
            [(x2 - corner_len, y1), (x2, y1), (x2, y1 + corner_len)],
            # Bottom-right
            [(x2, y2 - corner_len), (x2, y2), (x2 - corner_len, y2)],
            # Bottom-left
            [(x1 + corner_len, y2), (x1, y2), (x1, y2 - corner_len)]
        ]
        
        for corner in corners:
            cv2.polylines(frame, [np.array(corner)], False, self.accent_color, 2, cv2.LINE_AA)
    
    def _render_reticle(self, frame, bbox):
        """Render rotating circular reticle."""
        x1, y1, x2, y2 = bbox
        center_x = (x1 + x2) // 2
        center_y = (y1 + y2) // 2
        radius = min(x2 - x1, y2 - y1) // 2 + 20
        
        # Draw rotating circle segments
        for i in range(4):
            start_angle = self.reticle_angle + i * 90
            end_angle = start_angle + 60
            cv2.ellipse(frame, (center_x, center_y), (radius, radius),
                       0, start_angle, end_angle, self.secondary_color, 2, cv2.LINE_AA)
    
    def _render_scan_line(self, frame, bbox):
        """Render animated horizontal scan line."""
        x1, y1, x2, y2 = bbox
        
        # Animate scan line
        scan_y = y1 + self.scan_line_y
        if y1 <= scan_y <= y2:
            # Draw scan line with gradient effect
            cv2.line(frame, (x1, scan_y), (x2, scan_y), self.accent_color, 2, cv2.LINE_AA)
            # Glow effect
            cv2.line(frame, (x1, scan_y - 1), (x2, scan_y - 1), 
                    (self.accent_color[0]//2, self.accent_color[1]//2, self.accent_color[2]//2), 
                    1, cv2.LINE_AA)
            cv2.line(frame, (x1, scan_y + 1), (x2, scan_y + 1), 
                    (self.accent_color[0]//2, self.accent_color[1]//2, self.accent_color[2]//2), 
                    1, cv2.LINE_AA)
    
    def _render_landmark_nodes(self, frame, landmarks):
        """Render blinking landmark nodes."""
        # Only render subset of key landmarks to avoid clutter
        key_indices = [10, 152, 234, 454, 4, 61, 291, 33, 263]
        
        for idx in key_indices:
            if idx < len(landmarks):
                pt = landmarks[idx][:2]
                # Blinking effect
                if self.frame_count % 20 < 10:
                    cv2.circle(frame, pt, 3, self.accent_color, -1, cv2.LINE_AA)
                    cv2.circle(frame, pt, 5, self.accent_color, 1, cv2.LINE_AA)
    
    def _render_trait_panel(self, frame, traits, position):
        """Render trait data panel."""
        x, y = position
        panel_width = 300
        panel_height = 280
        
        # Semi-transparent panel background
        overlay = frame.copy()
        cv2.rectangle(overlay, (x, y), (x + panel_width, y + panel_height),
                     (20, 20, 20), -1)
        cv2.rectangle(overlay, (x, y), (x + panel_width, y + panel_height),
                     self.primary_color, 2)
        cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)
        
        # Panel title
        cv2.putText(frame, "PHENOTYPE ANALYSIS", (x + 10, y + 25),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, self.accent_color, 1, cv2.LINE_AA)
        
        # Trait data
        if traits:
            trait_lines = [
                f"Eye Color: {traits.get('eye_color', 'N/A').upper()}",
                f"Skin Tone: {traits.get('skin_tone', 'N/A').upper()}",
                f"Face Shape: {traits.get('face_shape', 'N/A').upper()}",
                f"Nose Width: {traits.get('nose_width_ratio', 0):.3f}",
                f"Nose Length: {traits.get('nose_length_ratio', 0):.3f}",
                f"Lip Fullness: {traits.get('lip_fullness', 0):.3f}",
                f"Eye Ratio: {traits.get('eye_aspect_ratio', 0):.3f}",
            ]
            
            for i, line in enumerate(trait_lines):
                cv2.putText(frame, line, (x + 10, y + 55 + i * 30),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.45, self.text_color, 1, cv2.LINE_AA)
    
    def _render_probability_panel(self, frame, probabilities, position):
        """Render probability distribution panel with animated bars."""
        x, y = position
        panel_width = 330
        panel_height = 350
        
        # Semi-transparent panel background
        overlay = frame.copy()
        cv2.rectangle(overlay, (x, y), (x + panel_width, y + panel_height),
                     (20, 20, 20), -1)
        cv2.rectangle(overlay, (x, y), (x + panel_width, y + panel_height),
                     self.primary_color, 2)
        cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)
        
        # Panel title
        cv2.putText(frame, "GEO-TRAIT PROBABILITY", (x + 10, y + 25),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, self.accent_color, 1, cv2.LINE_AA)
        
        # Animated probability bars
        if probabilities:
            bar_y = y + 50
            for region, prob in list(probabilities.items())[:7]:  # Top 7 regions
                # Smooth interpolation
                if region not in self.prob_bar_targets:
                    self.prob_bar_targets[region] = prob
                    self.prob_bar_values[region] = 0
                else:
                    self.prob_bar_targets[region] = prob
                
                current = self.prob_bar_values.get(region, 0)
                target = self.prob_bar_targets[region]
                self.prob_bar_values[region] = current + (target - current) * 0.15
                
                # Region name and animated percentage
                text = f"{region}: {self.prob_bar_values[region]:.1f}%"
                cv2.putText(frame, text, (x + 10, bar_y),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.4, self.text_color, 1, cv2.LINE_AA)
                
                # Animated probability bar
                bar_width = int((panel_width - 20) * (self.prob_bar_values[region] / 100))
                cv2.rectangle(frame, (x + 10, bar_y + 5), (x + 10 + bar_width, bar_y + 20),
                             self.secondary_color, -1)
                
                # Glow at bar tip
                if bar_width > 5:
                    cv2.circle(frame, (x + 10 + bar_width, bar_y + 12), 3,
                              self.accent_color, -1, cv2.LINE_AA)
                
                # Bar border
                cv2.rectangle(frame, (x + 10, bar_y + 5), (x + panel_width - 10, bar_y + 20),
                             self.primary_color, 1)
                
                bar_y += 40
    
    def _render_fps(self, frame, fps, position):
        """Render FPS counter."""
        x, y = position
        text = f"FPS: {int(fps)}"
        cv2.putText(frame, text, (x, y), cv2.FONT_HERSHEY_SIMPLEX,
                   0.6, self.accent_color, 2, cv2.LINE_AA)
    
    def _render_header(self, frame, position):
        """Render main header title."""
        x, y = position
        
        # Main title
        title = "PHENOTYPE BIOMETRIC SCANNER"
        text_size = cv2.getTextSize(title, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2)[0]
        text_x = x - text_size[0] // 2
        
        # Shadow
        cv2.putText(frame, title, (text_x + 2, y + 2), cv2.FONT_HERSHEY_SIMPLEX,
                   0.7, (0, 0, 0), 2, cv2.LINE_AA)
        # Main text
        cv2.putText(frame, title, (text_x, y), cv2.FONT_HERSHEY_SIMPLEX,
                   0.7, self.accent_color, 2, cv2.LINE_AA)
        
        # Subtitle
        subtitle = "Developed by Ashwin Asthana"
        sub_size = cv2.getTextSize(subtitle, cv2.FONT_HERSHEY_SIMPLEX, 0.4, 1)[0]
        sub_x = x - sub_size[0] // 2
        cv2.putText(frame, subtitle, (sub_x, y + 25), cv2.FONT_HERSHEY_SIMPLEX,
                   0.4, self.text_color, 1, cv2.LINE_AA)
    
    def _update_animation(self):
        """Update animation state for next frame."""
        self.frame_count += 1
        
        # Update scan line
        self.scan_line_y += self.scan_direction * 3
        if self.scan_line_y > 400 or self.scan_line_y < 0:
            self.scan_direction *= -1
        
        # Update reticle rotation
        self.reticle_angle = (self.reticle_angle + 2) % 360
