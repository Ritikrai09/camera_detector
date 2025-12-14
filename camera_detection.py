"""
Camera Image Detection Script
Captures images from webcam and performs basic object detection
"""

import cv2
import numpy as np
from datetime import datetime
import os


class CameraDetector:
    def __init__(self, camera_index=0, output_dir="captured_images"):
        """
        Initialize the camera detector
        
        Args:
            camera_index: Index of the camera (default: 0)
            output_dir: Directory to save captured images
        """
        self.camera_index = camera_index
        self.output_dir = output_dir
        self.cap = None
        
        # Create output directory if it doesn't exist
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
    
    def initialize_camera(self):
        """Initialize the camera"""
        self.cap = cv2.VideoCapture(self.camera_index)
        if not self.cap.isOpened():
            raise Exception(f"Error: Could not open camera {self.camera_index}")
        
        # Set camera properties
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        
        print(f"Camera {self.camera_index} initialized successfully")
        return True
    
    def detect_objects(self, frame):
        """
        Basic object detection using color thresholding
        This is a simple example - can be replaced with more advanced models
        
        Args:
            frame: Input frame from camera
            
        Returns:
            Processed frame with detection overlay
        """
        # Convert to HSV color space for better color detection
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Example: Detect red objects
        lower_red = np.array([0, 50, 50])
        upper_red = np.array([10, 255, 255])
        mask1 = cv2.inRange(hsv, lower_red, upper_red)
        
        lower_red = np.array([170, 50, 50])
        upper_red = np.array([180, 255, 255])
        mask2 = cv2.inRange(hsv, lower_red, upper_red)
        
        mask = mask1 + mask2
        
        # Find contours
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        # Draw bounding boxes around detected objects
        for contour in contours:
            area = cv2.contourArea(contour)
            if area > 500:  # Filter small detections
                x, y, w, h = cv2.boundingRect(contour)
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                cv2.putText(frame, "Object", (x, y - 10), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        
        return frame
    
    def capture_image(self, frame, filename=None):
        """
        Save the current frame as an image
        
        Args:
            frame: Frame to save
            filename: Optional custom filename
        """
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"image_{timestamp}.jpg"
        
        filepath = os.path.join(self.output_dir, filename)
        cv2.imwrite(filepath, frame)
        print(f"Image saved: {filepath}")
        return filepath
    
    def run(self, detection_mode=True, save_on_space=True):
        """
        Main loop to capture and process video frames
        
        Args:
            detection_mode: Enable object detection
            save_on_space: Save image when spacebar is pressed
        """
        if not self.initialize_camera():
            return
        
        print("\nControls:")
        print("  - Press 'q' to quit")
        print("  - Press 's' or SPACE to save current frame")
        print("  - Press 'd' to toggle detection mode")
        print("  - Press 'c' to capture image")
        
        detection_enabled = detection_mode
        
        try:
            while True:
                ret, frame = self.cap.read()
                if not ret:
                    print("Error: Failed to read frame")
                    break
                
                # Apply detection if enabled
                if detection_enabled:
                    frame = self.detect_objects(frame)
                
                # Add status text
                status = "Detection: ON" if detection_enabled else "Detection: OFF"
                cv2.putText(frame, status, (10, 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
                
                # Display the frame
                cv2.imshow('Camera Detection', frame)
                
                # Handle keyboard input
                key = cv2.waitKey(1) & 0xFF
                
                if key == ord('q'):
                    print("Quitting...")
                    break
                elif key == ord('s') or key == ord(' '):
                    self.capture_image(frame)
                elif key == ord('c'):
                    self.capture_image(frame)
                elif key == ord('d'):
                    detection_enabled = not detection_enabled
                    print(f"Detection mode: {'ON' if detection_enabled else 'OFF'}")
        
        except KeyboardInterrupt:
            print("\nInterrupted by user")
        
        finally:
            self.cleanup()
    
    def cleanup(self):
        """Release resources"""
        if self.cap is not None:
            self.cap.release()
        cv2.destroyAllWindows()
        print("Camera released and windows closed")


def main():
    """Main function to run the camera detector"""
    try:
        detector = CameraDetector(camera_index=0)
        detector.run(detection_mode=True, save_on_space=True)
    except Exception as e:
        print(f"Error: {e}")
        print("\nTroubleshooting:")
        print("1. Make sure your camera is connected")
        print("2. Try changing camera_index (0, 1, 2, etc.)")
        print("3. Check if another application is using the camera")


if __name__ == "__main__":
    main()

