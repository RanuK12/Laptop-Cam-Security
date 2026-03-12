import cv2
import os
import glob
import threading
from datetime import datetime

import config


class Recorder:
    """Writes video clips to disk when motion is happening. Thread-safe."""

    def __init__(self):
        os.makedirs(config.RECORDINGS_DIR, exist_ok=True)
        self._writer = None
        self._is_recording = False
        self._lock = threading.Lock()
        self._filepath = None

    @property
    def is_recording(self):
        return self._is_recording

    def start_recording(self, frame):
        with self._lock:
            if self._is_recording:
                return

            self._rotate_old_files()

            ts = datetime.now().strftime("%Y%m%d_%H%M%S")
            self._filepath = os.path.join(config.RECORDINGS_DIR, f"motion_{ts}.avi")

            h, w = frame.shape[:2]
            codec = cv2.VideoWriter_fourcc(*"XVID")
            self._writer = cv2.VideoWriter(self._filepath, codec, config.FPS, (w, h))
            self._is_recording = True
            print(f"[rec] started: {self._filepath}")

    def feed(self, frame):
        """Call this every frame while recording."""
        with self._lock:
            if self._is_recording and self._writer:
                self._writer.write(frame)

    def stop_recording(self):
        with self._lock:
            if not self._is_recording:
                return
            self._is_recording = False
            if self._writer:
                self._writer.release()
                self._writer = None
            print(f"[rec] saved: {self._filepath}")
            self._filepath = None

    def _rotate_old_files(self):
        """Delete oldest recordings if we're at the limit."""
        pattern = os.path.join(config.RECORDINGS_DIR, "motion_*.avi")
        files = sorted(glob.glob(pattern), key=os.path.getmtime)
        while len(files) >= config.MAX_RECORDINGS:
            victim = files.pop(0)
            try:
                os.remove(victim)
                print(f"[rec] rotated out: {os.path.basename(victim)}")
            except OSError:
                pass
