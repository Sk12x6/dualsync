import time
import subprocess
import re
import spotipy
from spotipy.oauth2 import SpotifyOAuth

# --- CONFIG ---
SPOTIFY_CLIENT_ID = "your_client_id"
SPOTIFY_CLIENT_SECRET = "your_client_secret"
SPOTIFY_REDIRECT_URI = "http://127.0.0.1:8888/callback"
POLL_INTERVAL = 5
# --------------

def get_spotify():
    return spotipy.Spotify(auth_manager=SpotifyOAuth(
        client_id=SPOTIFY_CLIENT_ID,
        client_secret=SPOTIFY_CLIENT_SECRET,
        redirect_uri=SPOTIFY_REDIRECT_URI,
        scope="user-modify-playback-state user-read-playback-state"
    ))

def get_apple_music_track():
    script = '''
    tell application "Music"
        if player state is playing then
            set t to name of current track
            set a to artist of current track
            return t & "||" & a
        end if
    end tell
    '''
    try:
        result = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
        output = result.stdout.strip()
        if "||" in output:
            parts = output.split("||")
            return parts[0].strip(), parts[1].strip()
        return None, None
    except:
        return None, None

def clean_title(title):
    title = re.sub(r'\(.*?\)', '', title)
    title = re.sub(r'\[.*?\]', '', title)
    return title.strip()

def mute_spotify():
    script = '''
    tell application "Spotify"
        set sound volume to 0
    end tell
    '''
    subprocess.run(["osascript", "-e", script], capture_output=True)

def play_on_spotify(sp, title, artist):
    query = f"{clean_title(title)} {artist}".strip()

    for attempt in range(3):
        try:
            results = sp.search(q=query, type="track", limit=1)
            break
        except Exception:
            print(f"[Spotify] Retrying... ({attempt + 1}/3)")
            time.sleep(3)
    else:
        print(f"[Spotify] Failed after 3 attempts: {query}")
        return

    items = results["tracks"]["items"]
    if not items:
        print(f"[Spotify] Not found: {query}")
        return

    track = items[0]
    devices = sp.devices()["devices"]
    if not devices:
        print("[Spotify] No active device. Open Spotify.")
        return

    sp.start_playback(device_id=devices[0]["id"], uris=[track["uri"]])
    time.sleep(2)
    mute_spotify()
    print(f"[Spotify] Synced + muted: {track['name']} - {track['artists'][0]['name']}")

def main():
    print("Watching Apple Music... play anything and Spotify will follow.\n")
    sp = get_spotify()
    last_track = None

    while True:
        title, artist = get_apple_music_track()
        if title and title != last_track:
            print(f"[Apple Music] Detected: {title} — {artist}")
            play_on_spotify(sp, title, artist)
            last_track = title
        time.sleep(POLL_INTERVAL)

if __name__ == "__main__":
    main()
