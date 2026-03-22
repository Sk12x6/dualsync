import subprocess
import time
import os
import sys
import threading
from PIL import Image, ImageDraw
import pystray

# --- CONFIG ---
SPOTIFY_PATH = r"C:\Users\YOUR_USERNAME\AppData\Local\Microsoft\WindowsApps\Spotify.exe"
APPLE_MUSIC_PATH = r"C:\Users\YOUR_USERNAME\AppData\Local\Microsoft\WindowsApps\AppleMusic.exe"
POLL_INTERVAL = 3
# --------------

DUAL_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dual.py")
sync_process = None
sync_started = False
icon = None

def is_running(name):
    result = subprocess.run(
        ["tasklist", "/FI", f"IMAGENAME eq {name}"],
        capture_output=True, text=True
    )
    return name in result.stdout

def open_app(path):
    subprocess.Popen([path])

def create_icon_image(color="gray"):
    img = Image.new("RGB", (64, 64), color=(30, 30, 30))
    draw = ImageDraw.Draw(img)
    c = {"green": (29, 185, 84), "gray": (100, 100, 100), "red": (220, 50, 50)}[color]
    draw.ellipse([8, 8, 56, 56], fill=c)
    return img

def set_status(text, color="gray"):
    if icon:
        icon.icon = create_icon_image(color)
        icon.title = f"DualSync — {text}"

def stop_sync(ico, item):
    global sync_process, sync_started
    if sync_process:
        sync_process.terminate()
        sync_started = False
    set_status("Stopped", "red")

def quit_app(ico, item):
    global sync_process
    if sync_process:
        sync_process.terminate()
    ico.stop()

def watcher():
    global sync_process, sync_started

    while True:
        sp = is_running("Spotify.exe")
        am = is_running("AppleMusic.exe")

        if sp and not am:
            set_status("Opening Apple Music...", "gray")
            open_app(APPLE_MUSIC_PATH)
            time.sleep(5)

        elif am and not sp:
            set_status("Opening Spotify...", "gray")
            open_app(SPOTIFY_PATH)
            time.sleep(8)

        if sp and am and not sync_started:
            set_status("Syncing", "green")
            sync_process = subprocess.Popen([sys.executable, DUAL_SCRIPT])
            sync_started = True

        if not sp and not am:
            if sync_started and sync_process:
                sync_process.terminate()
                sync_started = False
            set_status("Idle — open an app", "gray")

        time.sleep(POLL_INTERVAL)

def main():
    global icon

    menu = pystray.Menu(
        pystray.MenuItem("Stop Sync", stop_sync),
        pystray.MenuItem("Quit DualSync", quit_app)
    )

    icon = pystray.Icon(
        "DualSync",
        create_icon_image("gray"),
        "DualSync — Idle",
        menu
    )

    t = threading.Thread(target=watcher, daemon=True)
    t.start()

    icon.run()

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        with open("error.log", "a") as f:
            f.write(str(e) + "\n")
