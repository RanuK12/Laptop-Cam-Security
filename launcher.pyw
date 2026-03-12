"""
Launcher — runs the app windowless (.pyw extension = no console window).
Also handles first-run dependency checks and config validation.
"""
import subprocess
import sys
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

# -- Check dependencies before importing anything heavy --
try:
    import cv2          # noqa: F401
    import pystray      # noqa: F401
    import PIL          # noqa: F401
    import dotenv       # noqa: F401
    from twilio.rest import Client  # noqa: F401
except ImportError as err:
    import tkinter as tk
    from tkinter import messagebox

    root = tk.Tk()
    root.withdraw()
    install = messagebox.askyesno(
        "Security Cam — Missing packages",
        f"Missing: {err.name}\n\n"
        "Install all dependencies now?\n"
        "(runs: pip install -r requirements.txt)"
    )
    if install:
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"],
            creationflags=subprocess.CREATE_NEW_CONSOLE,
        )
        messagebox.showinfo("Security Cam", "Done! Please re-launch the app.")
    root.destroy()
    sys.exit(0)

# -- Warn if Twilio isn't configured yet --
from dotenv import load_dotenv
load_dotenv()

sid = os.getenv("TWILIO_ACCOUNT_SID", "")
if not sid or sid.startswith("your_"):
    import tkinter as tk
    from tkinter import messagebox

    root = tk.Tk()
    root.withdraw()
    messagebox.showwarning(
        "Security Cam — Setup",
        "Twilio is not configured yet.\n\n"
        "Edit the .env file with your credentials:\n"
        "  • TWILIO_ACCOUNT_SID\n"
        "  • TWILIO_AUTH_TOKEN\n"
        "  • MY_WHATSAPP_NUMBER\n\n"
        "The app will start, but WhatsApp notifications won't work."
    )
    root.destroy()

# -- Launch --
from main import SecurityCamApp
SecurityCamApp().run()
