import cv2
import time
import threading
import config


class MotionDetector:
    """
    Grabs frames from the webcam in a background thread and compares consecutive
    frames to detect motion. Uses simple frame differencing with gaussian blur
    to reduce noise — nothing fancy, but it works surprisingly well.
    """

    def __init__(self, on_motion_start=None, on_motion_end=None, on_frame=None):
        self.on_motion_start = on_motion_start  # called with (frame) when motion begins
        self.on_motion_end = on_motion_end      # called when motion stops
        self.on_frame = on_frame                # called every frame: (frame, is_motion)

        self._running = False
        self._paused = False
        self._thread = None
        self._cap = None
        self._lock = threading.Lock()

    def start(self):
        if self._running:
            return
        self._running = True
        self._paused = False
        self._thread = threading.Thread(target=self._detection_loop, daemon=True)
        self._thread.start()

    def stop(self):
        self._running = False
        if self._thread:
            self._thread.join(timeout=5)
            self._thread = None

    def pause(self):
        self._paused = True

    def resume(self):
        self._paused = False

    @property
    def is_running(self):
        return self._running and not self._paused

    def _open_camera(self):
        cap = cv2.VideoCapture(config.CAMERA_INDEX)
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, config.CAMERA_WIDTH)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, config.CAMERA_HEIGHT)
        return cap

    def _compute_motion_percent(self, prev_gray, curr_gray):
        """Returns the percentage of pixels that changed between two grayscale frames."""
        delta = cv2.absdiff(prev_gray, curr_gray)
        binary = cv2.threshold(delta, config.MOTION_THRESHOLD, 255, cv2.THRESH_BINARY)[1]
        binary = cv2.dilate(binary, None, iterations=2)

        changed = cv2.countNonZero(binary)
        total = binary.shape[0] * binary.shape[1]
        return (changed / total) * 100

    def _detection_loop(self):
        self._cap = self._open_camera()

        if not self._cap.isOpened():
            print("[!] Could not open camera — check if another app is using it")
            self._running = False
            return

        prev_gray = None
        in_motion = False
        quiet_since = None  # timestamp when motion last stopped

        while self._running:
            if self._paused:
                time.sleep(0.5)
                continue

            ok, frame = self._cap.read()
            if not ok:
                time.sleep(0.1)
                continue

            # convert to grayscale + blur to avoid false positives from noise
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray = cv2.GaussianBlur(gray, (21, 21), 0)

            # need at least 2 frames to compare
            if prev_gray is None:
                prev_gray = gray
                time.sleep(0.1)
                continue

            pct = self._compute_motion_percent(prev_gray, gray)
            motion_now = pct >= config.MOTION_MIN_AREA_PERCENT

            if self.on_frame:
                self.on_frame(frame, motion_now)

            # state machine: idle -> motion -> buffer -> idle
            if motion_now:
                quiet_since = None
                if not in_motion:
                    in_motion = True
                    if self.on_motion_start:
                        self.on_motion_start(frame)
            elif in_motion:
                # motion stopped, but wait for the buffer before we call it "done"
                if quiet_since is None:
                    quiet_since = time.time()
                elif time.time() - quiet_since >= config.RECORDING_BUFFER_SECS:
                    in_motion = False
                    quiet_since = None
                    if self.on_motion_end:
                        self.on_motion_end()

            prev_gray = gray
            time.sleep(1.0 / config.FPS)

        # cleanup
        self._cap.release()
        self._cap = None
