"""
Sound engine for biometric scanner audio feedback.
"""
import pygame
import os
import threading


class SoundEngine:
    """Manages event-driven audio playback for scanner interface."""
    
    def __init__(self, volume=0.3):
        """Initialize sound engine with volume control."""
        try:
            pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
            self.enabled = True
            self.volume = volume
            self.sounds = {}
            self._load_sounds()
        except:
            self.enabled = False
            print("Audio disabled - pygame.mixer initialization failed")
    
    def _load_sounds(self):
        """Load sound assets from assets/sounds directory."""
        sound_dir = os.path.join(os.path.dirname(__file__), 'assets', 'sounds')
        
        sound_files = {
            'detect': 'detect.wav',
            'lock': 'lock.wav',
            'scan': 'scan_loop.wav',
            'complete': 'complete.wav',
            'data': 'data.wav',
            'report': 'report.wav'
        }
        
        for key, filename in sound_files.items():
            path = os.path.join(sound_dir, filename)
            if os.path.exists(path):
                try:
                    sound = pygame.mixer.Sound(path)
                    sound.set_volume(self.volume)
                    self.sounds[key] = sound
                except:
                    pass
    
    def play(self, sound_name, async_play=True):
        """Play sound effect asynchronously."""
        if not self.enabled or sound_name not in self.sounds:
            return
        
        if async_play:
            threading.Thread(target=self._play_sound, args=(sound_name,), daemon=True).start()
        else:
            self._play_sound(sound_name)
    
    def _play_sound(self, sound_name):
        """Internal sound playback method."""
        try:
            self.sounds[sound_name].play()
        except:
            pass
    
    def stop_all(self):
        """Stop all playing sounds."""
        if self.enabled:
            pygame.mixer.stop()
    
    def cleanup(self):
        """Release audio resources."""
        if self.enabled:
            pygame.mixer.quit()
