import cv2

def get_frame(cap):
    """Reads one frame from webcam."""
    ret, frame = cap.read()
    if not ret:
        return None
    return frame

def init_camera():
    """Initializes webcam capture."""
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print(" Error: Cannot access webcam")
        return None
    return cap

def release_camera(cap):
    """Releases webcam resource."""
    cap.release()
    cv2.destroyAllWindows()
