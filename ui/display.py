import cv2

def show_frame(frame):
    """Displays frame in a window."""
    cv2.imshow("Sentio - Live Feed", frame)

def check_exit():
    """Check if user pressed 'q' to quit."""
    return cv2.waitKey(1) & 0xFF == ord('q')
