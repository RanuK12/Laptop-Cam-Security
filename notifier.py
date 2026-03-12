import time
import threading
from datetime import datetime

from twilio.rest import Client
import config


class WhatsAppNotifier:
    """
    Sends a WhatsApp message via the Twilio API whenever motion is detected.
    Has a built-in cooldown so we don't flood the user with 200 messages
    if someone is walking around the room for 10 minutes.
    """

    def __init__(self):
        self._last_sent_at = 0
        self._lock = threading.Lock()
        self._twilio = None
        self._ready = False

    def _ensure_client(self):
        """Lazy init — only creates the Twilio client when we actually need it."""
        if self._ready:
            return True

        sid = config.TWILIO_ACCOUNT_SID
        token = config.TWILIO_AUTH_TOKEN

        if not sid or not token:
            print("[notify] Twilio creds missing — notifications disabled")
            return False
        if not config.MY_WHATSAPP_NUMBER:
            print("[notify] WhatsApp number not set in .env")
            return False

        self._twilio = Client(sid, token)
        self._ready = True
        print("[notify] Twilio client ready")
        return True

    def send_alert(self):
        """Send a motion alert if cooldown has elapsed. Safe to call from any thread."""
        with self._lock:
            now = time.time()
            elapsed = now - self._last_sent_at
            if elapsed < config.NOTIFICATION_COOLDOWN_SECS:
                return  # too soon, skip

            if not self._ensure_client():
                return

            ts = datetime.now().strftime("%H:%M:%S — %d/%m/%Y")
            msg = (
                f"⚠️ Motion detected on your PC\n"
                f"🕐 {ts}\n\n"
                f"Check the recordings/ folder for video clips."
            )

            try:
                self._twilio.messages.create(
                    from_=config.TWILIO_WHATSAPP_FROM,
                    body=msg,
                    to=config.MY_WHATSAPP_NUMBER,
                )
                self._last_sent_at = now
                print(f"[notify] WhatsApp sent to {config.MY_WHATSAPP_NUMBER}")
            except Exception as exc:
                print(f"[notify] failed to send: {exc}")
