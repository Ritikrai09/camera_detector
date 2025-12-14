# Camera Image Detection Project

A Python project for real-time camera image detection and capture using OpenCV.

## Features

- Real-time camera feed display
- Basic object detection using color thresholding
- Image capture and saving functionality
- Interactive controls for detection and capture

## Requirements

- Python 3.7 or higher
- Webcam/camera connected to your system

## Setup

1. **Clone or navigate to the project directory:**
   ```bash
   cd camera_access
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python3 -m venv venv
   ```

3. **Activate the virtual environment:**
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the camera detection script:

```bash
python camera_detection.py
```

### Controls

- **'q'** - Quit the application
- **'s'** or **SPACE** - Save current frame as image
- **'c'** - Capture image
- **'d'** - Toggle detection mode on/off

### Output

Captured images are saved in the `captured_images/` directory with timestamps.

## Project Structure

```
camera_access/
├── camera_detection.py    # Main detection script
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── .gitignore           # Git ignore rules
└── captured_images/     # Directory for saved images (created automatically)
```

## Customization

### Change Camera Index

If you have multiple cameras, you can change the camera index:

```python
detector = CameraDetector(camera_index=1)  # Use second camera
```

### Modify Detection

The current implementation uses basic color thresholding for red object detection. You can:

1. Modify the color ranges in the `detect_objects()` method
2. Replace with more advanced models (YOLO, TensorFlow, etc.)
3. Add face detection using Haar cascades or deep learning models

### Example: Add Face Detection

```python
# Add to imports
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# In detect_objects method
gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
faces = face_cascade.detectMultiScale(gray, 1.1, 4)
for (x, y, w, h) in faces:
    cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
```

## Troubleshooting

### Camera Not Opening

- Make sure no other application is using the camera
- Try different camera indices (0, 1, 2, etc.)
- Check camera permissions on macOS/Linux

### Import Errors

- Make sure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt --force-reinstall`

### Performance Issues

- Reduce frame resolution in `initialize_camera()` method
- Disable detection mode for better performance

## License

This project is open source and available for personal and educational use.

