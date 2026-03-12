import os
from dotenv import load_dotenv

load_dotenv()

# --- Twilio WhatsApp config ---
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID", "")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN", "")
TWILIO_WHATSAPP_FROM = os.getenv("TWILIO_WHATSAPP_FROM", "whatsapp:+14155238886")
MY_WHATSAPP_NUMBER = os.getenv("MY_WHATSAPP_NUMBER", "")

# --- Camera ---
CAMERA_INDEX = 0
CAMERA_WIDTH = 640
CAMERA_HEIGHT = 480
FPS = 20.0

# --- Motion detection tuning ---
# pixel diff threshold (0-255). Lower = more sensitive. 25 works well for most webcams
MOTION_THRESHOLD = 25
# what % of the frame needs to change before we call it "motion"
MOTION_MIN_AREA_PERCENT = 1.5

# --- Recording ---
RECORDING_BUFFER_SECS = 5       # keep recording N secs after motion stops
MAX_RECORDINGS = 50             # auto-delete oldest when this limit is hit
RECORDINGS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "recordings")

# --- Notification throttling ---
NOTIFICATION_COOLDOWN_SECS = 30  # don't spam: min seconds between WhatsApp messages
