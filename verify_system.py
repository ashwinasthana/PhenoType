#!/usr/bin/env python3
"""
System Verification Script
Tests all dependencies and system requirements before running the main application.
"""

import sys
import importlib

def check_python_version():
    """Check if Python version is 3.10 or higher."""
    print("Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 10:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} - OK")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor}.{version.micro} - FAILED")
        print("   Required: Python 3.10 or higher")
        return False

def check_dependencies():
    """Check if all required packages are installed."""
    print("\nChecking dependencies...")
    
    dependencies = {
        'cv2': 'opencv-python',
        'mediapipe': 'mediapipe',
        'numpy': 'numpy',
        'scipy': 'scipy'
    }
    
    all_ok = True
    for module, package in dependencies.items():
        try:
            mod = importlib.import_module(module)
            version = getattr(mod, '__version__', 'unknown')
            print(f"✅ {package} ({version}) - OK")
        except ImportError:
            print(f"❌ {package} - NOT FOUND")
            print(f"   Install with: pip install {package}")
            all_ok = False
    
    return all_ok

def check_camera():
    """Check if camera is accessible."""
    print("\nChecking camera access...")
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            ret, frame = cap.read()
            cap.release()
            if ret:
                print("✅ Camera accessible - OK")
                return True
            else:
                print("⚠️  Camera opened but cannot read frames")
                return False
        else:
            print("❌ Cannot open camera")
            print("   Check if camera is connected and not in use")
            return False
    except Exception as e:
        print(f"❌ Camera check failed: {e}")
        return False

def check_files():
    """Check if all required files exist."""
    print("\nChecking project files...")
    
    required_files = [
        'main.py',
        'camera_feed.py',
        'face_mesh_tracker.py',
        'trait_extractor.py',
        'probability_engine.py',
        'hud_renderer.py',
        'disclaimer_overlay.py',
        'phenotype_data.json',
        'requirements.txt'
    ]
    
    import os
    all_ok = True
    for filename in required_files:
        if os.path.exists(filename):
            print(f"✅ {filename} - OK")
        else:
            print(f"❌ {filename} - NOT FOUND")
            all_ok = False
    
    return all_ok

def check_json_validity():
    """Check if phenotype_data.json is valid."""
    print("\nChecking data file validity...")
    try:
        import json
        with open('phenotype_data.json', 'r') as f:
            data = json.load(f)
        
        if len(data) > 0:
            print(f"✅ phenotype_data.json - OK ({len(data)} regions)")
            return True
        else:
            print("⚠️  phenotype_data.json is empty")
            return False
    except FileNotFoundError:
        print("❌ phenotype_data.json not found")
        return False
    except json.JSONDecodeError as e:
        print(f"❌ phenotype_data.json invalid JSON: {e}")
        return False

def main():
    """Run all verification checks."""
    print("=" * 60)
    print("Phenotype Bio-Scanner - System Verification")
    print("=" * 60)
    print()
    
    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", check_dependencies),
        ("Project Files", check_files),
        ("Data File", check_json_validity),
        ("Camera Access", check_camera)
    ]
    
    results = []
    for name, check_func in checks:
        try:
            result = check_func()
            results.append((name, result))
        except Exception as e:
            print(f"❌ {name} check failed with error: {e}")
            results.append((name, False))
        print()
    
    # Summary
    print("=" * 60)
    print("VERIFICATION SUMMARY")
    print("=" * 60)
    
    all_passed = all(result for _, result in results)
    
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {name}")
    
    print()
    if all_passed:
        print("🎉 All checks passed! System is ready.")
        print("Run the application with: python main.py")
        return 0
    else:
        print("⚠️  Some checks failed. Please fix the issues above.")
        print("Refer to TROUBLESHOOTING.md for help.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
