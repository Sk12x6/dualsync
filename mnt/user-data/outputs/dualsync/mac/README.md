# DualSync — Mac

> Play Apple Music for lossless quality. Spotify mirrors silently. Wrapped stays accurate.

---

## How it works

```
You play anything on Apple Music
        ↓
AppleScript reads current track + artist natively
        ↓
Spotify searches + plays same track
        ↓
AppleScript sets Spotify volume to 0
        ↓
You hear Apple Music lossless. Spotify logs the play. Wrapped ✓
```

---

## Files

| File | Purpose |
|------|---------|
| `dual.py` | Core sync — Apple Music → Spotify (run this always) |
| `seek_sync.py` | Scrub on Spotify → Apple Music jumps to same position |
| `playpause_sync.py` | Play/pause on either app → other follows |
| `requirements.txt` | Python dependencies |

---

## Setup

### 1. Install Python 3
```bash
python3 --version
```
If not installed: `brew install python` or download from [python.org](https://python.org)

### 2. Install dependencies
```bash
pip3 install -r requirements.txt
```

### 3. Spotify Developer App
- Go to [developer.spotify.com/dashboard](https://developer.spotify.com/dashboard)
- Create App → select **Web API**
- Add redirect URI: `http://127.0.0.1:8888/callback`
- Copy **Client ID** and **Client Secret**
- Go to **User Management** → add your Spotify account email

### 4. Fill in credentials
Open each script and update:
```python
SPOTIFY_CLIENT_ID = "your_client_id"
SPOTIFY_CLIENT_SECRET = "your_client_secret"
```

### 5. Allow Automation permissions (first run)
macOS will ask permission to control Music and Spotify.
Click **Allow** when prompted. If it doesn't appear:
- System Settings → Privacy & Security → Automation
- Enable Terminal to control **Music** and **Spotify**

### 6. Run

Open terminal tabs — one per script you want:
```bash
# Always run this
python3 dual.py

# Optional — seek sync (scrub on Spotify → Apple Music follows)
python3 seek_sync.py

# Optional — play/pause sync
python3 playpause_sync.py
```

First run opens browser for Spotify login → authorize once → cached forever.

### 7. Auto-start on boot (optional)
Create a shell script and add it to Login Items:

```bash
#!/bin/bash
cd /path/to/mac/folder
python3 dual.py &
python3 seek_sync.py &
python3 playpause_sync.py &
```

Save as `start.sh`, then:
- System Settings → General → Login Items → add `start.sh`

---

## Requirements

- macOS (any recent version)
- Python 3.8+
- Spotify desktop app
- Apple Music (built into macOS)
- Spotify Premium (required for playback API)

---

## Mac vs Windows

| Feature | Windows | Mac |
|---------|---------|-----|
| Song sync | ✅ | ✅ |
| Seek sync | ❌ (Apple Music ignores it) | ✅ (AppleScript native) |
| Play/pause sync | ⚠️ Unreliable | ✅ |
| Auto-launch both apps | ✅ | ❌ |
| Tray icon | ✅ | ❌ |
