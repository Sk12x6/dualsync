# DualSync — Windows

> Play Apple Music for lossless quality. Spotify mirrors silently. Wrapped stays accurate.

---

## How it works

```
You open Apple Music or Spotify
        ↓
Launcher detects it and opens the other app automatically
        ↓
Both apps running → sync starts
        ↓
You play anything on Apple Music
        ↓
Windows Media Session API detects the track
        ↓
Spotify searches + plays the same track (muted in Volume Mixer)
        ↓
You hear Apple Music lossless. Spotify logs the play. Wrapped ✓
```

---

## Files

| File | Purpose |
|------|---------|
| `dual.py` | Core sync — Apple Music → Spotify |
| `launcher.py` | Tray icon watcher — auto-opens both apps |
| `start.bat` | Silent double-click launcher |
| `requirements.txt` | Python dependencies |

---

## Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Spotify Developer App
- Go to [developer.spotify.com/dashboard](https://developer.spotify.com/dashboard)
- Create App → select **Web API**
- Add redirect URI: `http://127.0.0.1:8888/callback`
- Copy **Client ID** and **Client Secret**
- Go to **User Management** → add your Spotify account email

### 3. Fill in credentials
Open `dual.py` and update:
```python
SPOTIFY_CLIENT_ID = "your_client_id"
SPOTIFY_CLIENT_SECRET = "your_client_secret"
```

### 4. Update paths in launcher.py
Open `launcher.py` and update with your Windows username:
```python
SPOTIFY_PATH = r"C:\Users\YOUR_USERNAME\AppData\Local\Microsoft\WindowsApps\Spotify.exe"
APPLE_MUSIC_PATH = r"C:\Users\YOUR_USERNAME\AppData\Local\Microsoft\WindowsApps\AppleMusic.exe"
```
To find exact paths run `where Spotify.exe` and `where AppleMusic.exe` in terminal.

### 5. First run — authorize Spotify (one time only)
```bash
python launcher.py
```
Browser opens → log in → authorize → cached forever.

### 6. Daily use
Double-click `start.bat` — tray icon appears (bottom right `^` arrow).
- 🟢 Green = syncing
- ⚫ Gray = idle
- 🔴 Red = stopped
- Right-click → Stop Sync or Quit

### 7. Auto-start on boot (optional)
1. `Win + R` → `shell:startup` → Enter
2. Paste a shortcut of `start.bat` in that folder
3. Every boot → everything starts silently

---

## Requirements

- Windows 10/11
- Python 3.8+
- Spotify desktop app
- Apple Music (Microsoft Store)
- Spotify Premium (required for playback API)

---

## Notes

- Only Spotify gets muted in Volume Mixer — system volume untouched
- Script retries 3 times on network timeout before skipping a song
- `(From "...")` and `[feat. ...]` tags stripped from titles before searching
- Artist field cleaned to remove album name clutter from Windows Media API
