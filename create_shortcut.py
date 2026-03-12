"""
One-time setup script: generates a .ico file and creates a desktop shortcut.
Run this once after cloning:  python create_shortcut.py
"""
import os
import sys
import subprocess

from PIL import Image, ImageDraw


def generate_ico():
    sizes = [16, 32, 48, 64, 128, 256]
    imgs = []

    for s in sizes:
        img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        m = s // 8
        cx, cy = s // 2, s // 2

        # red circle bg
        d.ellipse([m, m, s - m, s - m],
                  fill=(220, 38, 38, 255), outline=(255, 255, 255, 255),
                  width=max(1, s // 32))
        # white lens
        r1 = s // 5
        d.ellipse([cx - r1, cy - r1, cx + r1, cy + r1], fill=(255, 255, 255, 255))
        # red pupil
        r2 = s // 10
        d.ellipse([cx - r2, cy - r2, cx + r2, cy + r2], fill=(220, 38, 38, 255))

        imgs.append(img)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "security_cam.ico")
    imgs[0].save(out, format="ICO", sizes=[(s, s) for s in sizes], append_images=imgs[1:])
    print(f"  icon -> {out}")
    return out


def make_shortcut(ico_path):
    here = os.path.dirname(os.path.abspath(__file__))
    launcher = os.path.join(here, "launcher.pyw")
    desktop = os.path.join(os.path.expanduser("~"), "Desktop")
    lnk = os.path.join(desktop, "Security Cam.lnk")

    pythonw = os.path.join(os.path.dirname(sys.executable), "pythonw.exe")
    if not os.path.exists(pythonw):
        pythonw = "pythonw"

    ps = f'''
$s = (New-Object -ComObject WScript.Shell).CreateShortcut("{lnk}")
$s.TargetPath = "{pythonw}"
$s.Arguments = '"{launcher}"'
$s.WorkingDirectory = "{here}"
$s.IconLocation = "{ico_path}"
$s.Description = "Security Cam - motion detection surveillance"
$s.Save()
'''
    r = subprocess.run(["powershell", "-NoProfile", "-Command", ps],
                       capture_output=True, text=True)
    if r.returncode == 0:
        print(f"  shortcut -> {lnk}")
    else:
        print(f"  [error] {r.stderr.strip()}")


if __name__ == "__main__":
    print("Setting up Security Cam...\n")
    ico = generate_ico()
    make_shortcut(ico)
    print("\nDone! Look for 'Security Cam' on your desktop.")
