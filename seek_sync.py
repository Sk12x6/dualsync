import time
import subprocess
import spotipy
from spotipy.oauth2 import SpotifyOAuth

# --- CONFIG ---
SPOTIFY_CLIENT_ID = "your_client_id"
SPOTIFY_CLIENT_SECRET = "your_client_secret"
SPOTIFY_REDIRECT_URI = "http://127.0.0.1:8888/callback"
POLL_INTERVAL = 2
SEEK_THRESHOLD = 5  # seconds difference to trigger seek
# --------------

def get_spotify():
    return spotipy.Spotify(auth_manager=SpotifyOAuth(
        client_id=SPOTIFY_CLIENT_ID,
        client_secret=SPOTIFY_CLIENT_SECRET,
        redirect_uri=SPOTIFY_REDIRECT_URI,
        scope="user-read-playback-state"
    ))

def get_spotify_position(sp):
    try:
        playback = sp.current_playback()
        if playback and playback["is_playing"]:
            return playback["progress_ms"] / 1000
        return None
    except:
        return None

def seek_apple_music(position_seconds):
    script = f'''
    tell application "Music"
        set player position to {position_seconds}
    end tell
    '''
    result = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
    if result.returncode == 0:
        print(f"[Apple Music] Seeked to {position_seconds:.1f}s")
    else:
        print(f"[Apple Music] Seek failed: {result.stderr.strip()}")

def main():
    print("Seek sync running — scrub on Spotify, Apple Music follows.\n")
    sp = get_spotify()
    last_sp_pos = None
    last_time = None

    while True:
        sp_pos = get_spotify_position(sp)
        now = time.time()

        if sp_pos is not None:
            if last_sp_pos is not None and last_time is not None:
                elapsed = now - last_time
                expected_pos = last_sp_pos + elapsed
                diff = abs(sp_pos - expected_pos)

                if diff > SEEK_THRESHOLD:
                    print(f"[Spotify] Seek detected → {sp_pos:.1f}s")
                    seek_apple_music(sp_pos)

            last_sp_pos = sp_pos
            last_time = now

        time.sleep(POLL_INTERVAL)

if __name__ == "__main__":
    main()
