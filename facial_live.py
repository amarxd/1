import cv2
import os
from datetime import datetime

def capture_facial_image():
    os.makedirs('data/facial', exist_ok=True)
    
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        return None
    
    ret, frame = cap.read()
    
    if ret:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"data/facial/facial_capture_{timestamp}.jpg"
        cv2.imwrite(filename, frame)
        cap.release()
        cv2.destroyAllWindows()
        return filename
    else:
        cap.release()
        cv2.destroyAllWindows()
        return None
