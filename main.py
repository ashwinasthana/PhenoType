"""
Real-Time Facial Phenotype Bio-Scanner with Holographic HUD
Main application entry point.
"""
import cv2
import sys
from camera_feed import CameraFeed
from face_mesh_tracker import FaceMeshTracker
from trait_extractor import TraitExtractor
from probability_engine import ProbabilityEngine
from hud_renderer import HUDRenderer
from disclaimer_overlay import DisclaimerOverlay


class PhenotypeBioScanner:
    """Main application class for real-time phenotype scanning."""
    
    def __init__(self):
        """Initialize all system components."""
        print("Initializing Phenotype Bio-Scanner...")
        
        # Initialize modules
        self.camera = CameraFeed(camera_id=0, target_fps=30)
        self.face_tracker = FaceMeshTracker()
        self.trait_extractor = TraitExtractor()
        self.probability_engine = ProbabilityEngine('phenotype_data.json')
        self.hud_renderer = HUDRenderer()
        self.disclaimer = DisclaimerOverlay()
        
        # State variables
        self.current_traits = {}
        self.current_probabilities = {}
        
        print("System initialized. Press 'q' to quit.")
    
    def run(self):
        """Main execution loop."""
        try:
            while True:
                # Capture frame
                success, frame, fps = self.camera.read_frame()
                if not success:
                    print("Failed to read frame from camera")
                    break
                
                # Process face landmarks
                landmarks = self.face_tracker.process_frame(frame)
                landmarks_coords = None
                
                if landmarks:
                    # Convert to pixel coordinates
                    landmarks_coords = self.face_tracker.get_landmark_coords(
                        landmarks, frame.shape
                    )
                    
                    # Extract phenotype traits
                    self.current_traits = self.trait_extractor.extract_all_traits(
                        landmarks_coords, frame
                    )
                    
                    # Calculate probability distribution
                    self.current_probabilities = self.probability_engine.calculate_probabilities(
                        self.current_traits
                    )
                
                # Render HUD overlay
                frame = self.hud_renderer.render_frame(
                    frame,
                    landmarks_coords,
                    self.current_traits,
                    self.current_probabilities,
                    fps
                )
                
                # Render disclaimer
                frame = self.disclaimer.render(frame)
                
                # Display frame
                cv2.imshow('Phenotype Bio-Scanner', frame)
                
                # Check for quit command
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
                    
        except KeyboardInterrupt:
            print("\nShutdown requested...")
        except Exception as e:
            print(f"Error: {e}")
            import traceback
            traceback.print_exc()
        finally:
            self.cleanup()
    
    def cleanup(self):
        """Release all resources."""
        print("Cleaning up resources...")
        self.camera.release()
        self.face_tracker.close()
        cv2.destroyAllWindows()
        print("Shutdown complete.")


def main():
    """Application entry point."""
    print("=" * 60)
    print("Real-Time Facial Phenotype Bio-Scanner")
    print("Holographic Biometric HUD Interface")
    print("=" * 60)
    print()
    
    scanner = PhenotypeBioScanner()
    scanner.run()


if __name__ == "__main__":
    main()
