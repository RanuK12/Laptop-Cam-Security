"""
Laptop-Cam-Security
Lightweight motion-detection security system that runs from the system tray.
Detects movement via webcam, records video clips, and sends WhatsApp alerts.
"""

import os
import threading

from PIL import Image, ImageDraw
import pystray

from motion_detector import MotionDetector
from recorder import Recorder
from notifier import WhatsAppNotifier


class SecurityCamApp:

    def __init__(self):
        self.recorder = Recorder()
        self.notifier = WhatsAppNotifier()
        self.detector = MotionDetector(
            on_motion_start=self._handle_motion_start,
            on_motion_end=self._handle_motion_end,
            on_frame=self._handle_frame,
        )
        self._watching = False
        self._tray = None

    # ── motion callbacks ─────────────────────────────────────────

    def _handle_motion_start(self, frame):
        self.recorder.start_recording(frame)
        # send the WhatsApp alert in its own thread so we don't block the detector
        threading.Thread(target=self.notifier.send_alert, daemon=True).start()

    def _handle_motion_end(self):
        self.recorder.stop_recording()

    def _handle_frame(self, frame, has_motion):
        if self.recorder.is_recording:
            self.recorder.feed(frame)

    # ── tray menu actions ────────────────────────────────────────

    def _start_watching(self, icon=None, item=None):
        if self._watching:
            return
        self._watching = True
        self.detector.start()
        print("[*] Surveillance ON")
        self._refresh_tray()

    def _go_to_sleep(self, icon=None, item=None):
        if not self._watching:
            return
        self._watching = False
        self.detector.pause()
        if self.recorder.is_recording:
            self.recorder.stop_recording()
        print("[*] Sleep mode")
        self._refresh_tray()

    def _exit(self, icon=None, item=None):
        print("[*] Shutting down...")
        self.detector.stop()
        if self.recorder.is_recording:
            self.recorder.stop_recording()
        if self._tray:
            self._tray.stop()

    def _open_recordings(self, icon=None, item=None):
        folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "recordings")
        os.startfile(folder)

    # ── tray icon ────────────────────────────────────────────────

    def _make_icon(self, color):
        sz = 64
        img = Image.new("RGBA", (sz, sz), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.ellipse([4, 4, sz - 4, sz - 4], fill=color, outline="white", width=2)
        d.ellipse([22, 22, 42, 42], fill="white")  # lens
        return img

    def _refresh_tray(self):
        if not self._tray:
            return
        if self._watching:
            self._tray.icon = self._make_icon("red")
            self._tray.title = "Security Cam — watching"
        else:
            self._tray.icon = self._make_icon("gray")
            self._tray.title = "Security Cam — sleeping"

    # ── run ───────────────────────────────────────────────────────

    def run(self):
        menu = pystray.Menu(
            pystray.MenuItem(
                "Start surveillance",
                self._start_watching,
                enabled=lambda item: not self._watching,
            ),
            pystray.MenuItem(
                "Sleep mode",
                self._go_to_sleep,
                enabled=lambda item: self._watching,
            ),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("Open recordings folder", self._open_recordings),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("Quit", self._exit),
        )

        self._tray = pystray.Icon(
            "security-cam",
            self._make_icon("gray"),
            "Security Cam — sleeping",
            menu,
        )

        print("[*] Security Cam is running. Right-click the tray icon to control it.")
        self._tray.run()


if __name__ == "__main__":
    app = SecurityCamApp()
    app.run()
