"""
Enhanced holographic HUD renderer with professional UI refinements.
"""
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import os


class EnhancedHUDRenderer:
    """Renders refined biometric HUD with professional typography and glass effects."""
    
    def __init__(self):
        """Initialize enhanced HUD renderer."""
        self.scan_line_y = 0
        self.scan_direction = 1
        self.reticle_angle = 0
        self.frame_count = 0
        self.prob_bar_values = {}
        self.prob_bar_targets = {}
        
        # Colors
        self.primary_color = (255, 200, 0)
        self.secondary_color = (255, 150, 0)
        self.accent_color = (0, 255, 255)
        self.text_color = (255, 255, 255)
        
        # Load fonts
        self._load_fonts()
        
        # Status tracking
        self.face_detected = False
        self.traits_complete = False
        self.stability_index = 0
    
    def _load_fonts(self):
        """Load professional fonts for UI."""
        try:
            font_path = "/System/Library/Fonts/Supplemental/Arial.ttf"
            self.font_large = ImageFont.truetype(font_path, 32)
            self.font_medium = ImageFont.truetype(font_path, 20)
            self.font_small = ImageFont.truetype(font_path, 16)
        except:
            self.font_large = ImageFont.load_default()
            self.font_medium = ImageFont.load_default()
            self.font_small = ImageFont.load_default()
    
    def render_frame(self, frame, landmarks_coords, traits, probabilities, fps):
        """Render complete enhanced HUD overlay."""
        h, w = frame.shape[:2]
        
        # Create PIL image for text rendering
        pil_img = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        draw = ImageDraw.Draw(pil_img, 'RGBA')
        
        # Update status
        self.face_detected = landmarks_coords is not None
        self.traits_complete = bool(traits)
        if self.face_detected:
            self.stability_index = min(100, self.stability_index + 2)
        else:
            self.stability_index = max(0, self.stability_index - 5)
        
        # Render branding header
        self._render_header(draw, w)
        
        # Render status indicator
        self._render_status(draw, (20, 100))
        
        # Convert back to OpenCV
        frame = cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)
        overlay = frame.copy()
        
        if landmarks_coords:
            bbox = self._get_face_bbox(landmarks_coords)
            
            # Render refined reticle
            self._render_refined_reticle(overlay, bbox)
            
            # Render scan line
            self._render_scan_line(overlay, bbox)
            
            # Render landmark nodes (reduced)
            self._render_landmark_nodes(overlay, landmarks_coords)
        
        # Render glass panels
        self._render_glass_panel(overlay, (20, 180), (300, 280))
        self._render_glass_panel(overlay, (w - 350, 180), (330, 350))
        
        # Render trait data
        self._render_trait_panel_enhanced(frame, traits, (30, 190))
        
        # Render animated probability bars
        self._render_probability_panel_enhanced(frame, probabilities, (w - 340, 190))
        
        # Render FPS
        cv2.putText(frame, f"FPS: {int(fps)}", (20, 50),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, self.accent_color, 2)
        
        # Update animation
        self._update_animation()
        
        # Blend overlay
        result = cv2.addWeighted(frame, 0.7, overlay, 0.3, 0)
        
        return result
    
    def _render_header(self, draw, w):
        """Render professional branding header."""
        header_text = "PHENOTYPE v1.0"
        subtitle_text = "Biometric Phenotype Scanner"
        
        # Get text size
        bbox1 = draw.textbbox((0, 0), header_text, font=self.font_large)
        bbox2 = draw.textbbox((0, 0), subtitle_text, font=self.font_small)
        
        w1 = bbox1[2] - bbox1[0]
        w2 = bbox2[2] - bbox2[0]
        
        # Draw with shadow
        x1 = (w - w1) // 2
        x2 = (w - w2) // 2
        
        draw.text((x1+2, 22), header_text, font=self.font_large, fill=(0, 0, 0, 180))
        draw.text((x1, 20), header_text, font=self.font_large, fill=(0, 255, 255, 255))
        
        draw.text((x2+1, 56), subtitle_text, font=self.font_small, fill=(0, 0, 0, 180))
        draw.text((x2, 55), subtitle_text, font=self.font_small, fill=(255, 255, 255, 200))
    
    def _render_status(self, draw, position):
        """Render system status indicator."""
        x, y = position
        
        status_text = f"SCAN STATUS: {'ACTIVE' if self.face_detected else 'STANDBY'}"
        trait_text = f"TRAIT MAPPING: {'COMPLETE' if self.traits_complete else 'PENDING'}"
        stability_text = f"STABILITY INDEX: {self.stability_index}%"
        
        status_color = (0, 255, 0, 255) if self.face_detected else (255, 100, 0, 255)
        
        draw.text((x, y), status_text, font=self.font_small, fill=status_color)
        draw.text((x, y+20), trait_text, font=self.font_small, fill=(255, 255, 255, 200))
        draw.text((x, y+40), stability_text, font=self.font_small, fill=(0, 255, 255, 200))
    
    def _get_face_bbox(self, landmarks):
        """Calculate face bounding box."""
        xs = [lm[0] for lm in landmarks]
        ys = [lm[1] for lm in landmarks]
        return (min(xs) - 30, min(ys) - 30, max(xs) + 30, max(ys) + 30)
    
    def _render_refined_reticle(self, frame, bbox):
        """Render refined reticle with micro tick marks."""
        x1, y1, x2, y2 = bbox
        center_x = (x1 + x2) // 2
        center_y = (y1 + y2) // 2
        radius = min(x2 - x1, y2 - y1) // 2 + 20
        
        # Main circle segments (thinner)
        for i in range(4):
            start_angle = self.reticle_angle + i * 90
            end_angle = start_angle + 60
            cv2.ellipse(frame, (center_x, center_y), (radius, radius),
                       0, start_angle, end_angle, self.secondary_color, 1, cv2.LINE_AA)
        
        # Micro tick marks
        for i in range(0, 360, 15):
            angle_rad = np.radians(i + self.reticle_angle)
            x_outer = int(center_x + radius * np.cos(angle_rad))
            y_outer = int(center_y + radius * np.sin(angle_rad))
            x_inner = int(center_x + (radius - 5) * np.cos(angle_rad))
            y_inner = int(center_y + (radius - 5) * np.sin(angle_rad))
            cv2.line(frame, (x_inner, y_inner), (x_outer, y_outer),
                    self.primary_color, 1, cv2.LINE_AA)
    
    def _render_scan_line(self, frame, bbox):
        """Render animated scan line."""
        x1, y1, x2, y2 = bbox
        scan_y = y1 + self.scan_line_y
        
        if y1 <= scan_y <= y2:
            cv2.line(frame, (x1, scan_y), (x2, scan_y), self.accent_color, 2, cv2.LINE_AA)
            cv2.line(frame, (x1, scan_y - 1), (x2, scan_y - 1),
                    (self.accent_color[0]//2, self.accent_color[1]//2, self.accent_color[2]//2),
                    1, cv2.LINE_AA)
    
    def _render_landmark_nodes(self, frame, landmarks):
        """Render reduced landmark nodes."""
        key_indices = [10, 152, 234, 454, 4, 61, 291]
        for idx in key_indices:
            if idx < len(landmarks) and self.frame_count % 20 < 10:
                pt = landmarks[idx][:2]
                cv2.circle(frame, pt, 2, self.accent_color, -1, cv2.LINE_AA)
    
    def _render_glass_panel(self, frame, position, size):
        """Render glass effect panel."""
        x, y = position
        w, h = size
        
        overlay = frame.copy()
        cv2.rectangle(overlay, (x, y), (x + w, y + h), (20, 20, 20), -1)
        cv2.rectangle(overlay, (x, y), (x + w, y + h), self.primary_color, 2)
        cv2.addWeighted(overlay, 0.35, frame, 0.65, 0, frame)
    
    def _render_trait_panel_enhanced(self, frame, traits, position):
        """Render trait panel with enhanced typography."""
        x, y = position
        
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
                cv2.putText(frame, line, (x, y + i * 30),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.45, self.text_color, 1, cv2.LINE_AA)
    
    def _render_probability_panel_enhanced(self, frame, probabilities, position):
        """Render animated probability bars."""
        x, y = position
        
        if probabilities:
            bar_y = y
            for region, prob in list(probabilities.items())[:7]:
                # Smooth interpolation
                if region not in self.prob_bar_targets:
                    self.prob_bar_targets[region] = prob
                    self.prob_bar_values[region] = 0
                else:
                    self.prob_bar_targets[region] = prob
                
                current = self.prob_bar_values.get(region, 0)
                target = self.prob_bar_targets[region]
                self.prob_bar_values[region] = current + (target - current) * 0.1
                
                # Draw text
                text = f"{region}: {self.prob_bar_values[region]:.1f}%"
                cv2.putText(frame, text, (x, bar_y),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.4, self.text_color, 1, cv2.LINE_AA)
                
                # Draw animated bar
                bar_width = int(300 * (self.prob_bar_values[region] / 100))
                cv2.rectangle(frame, (x, bar_y + 5), (x + bar_width, bar_y + 20),
                             self.secondary_color, -1)
                
                # Glow at tip
                if bar_width > 0:
                    cv2.circle(frame, (x + bar_width, bar_y + 12), 3,
                              self.accent_color, -1, cv2.LINE_AA)
                
                # Border
                cv2.rectangle(frame, (x, bar_y + 5), (x + 300, bar_y + 20),
                             self.primary_color, 1)
                
                bar_y += 40
    
    def _update_animation(self):
        """Update animation state."""
        self.frame_count += 1
        self.scan_line_y += self.scan_direction * 3
        if self.scan_line_y > 400 or self.scan_line_y < 0:
            self.scan_direction *= -1
        self.reticle_angle = (self.reticle_angle + 1) % 360
