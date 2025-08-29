from capture.capture import init_camera, get_frame, release_camera
from detect.face_detect import detect_faces
from ui.display import show_frame, check_exit
from logs.logger import init_logger, log_detection

def run_sentio():
    cap = init_camera()
    if cap is None:
        return
    
    init_logger()
    frame_no = 0

    while True:
        frame = get_frame(cap)
        if frame is None:
            break

        frame_no += 1

        # Detect faces
        processed_frame, count = detect_faces(frame)

        # Log results
        log_detection(frame_no, count)

        # Show output
        show_frame(processed_frame)

        # Exit on 'q'
        if check_exit():
            break

    release_camera(cap)

if __name__ == "__main__":
    run_sentio()
