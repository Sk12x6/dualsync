import time
import subprocess
import spotipy
from spotipy.oauth2 import SpotifyOAuth

# --- CONFIG ---
SPOTIFY_CLIENT_ID = "your_client_id"
SPOTIFY_CLIENT_SECRET = "your_client_secret"
SPOTIFY_REDIRECT_URI = "http://127.0.0.1:8888/callback"
POLL_INTERVAL = 2
# --------------

def get_spotify():
    return spotipy.Spotify(auth_manager=SpotifyOAuth(
        client_id=SPOTIFY_CLIENT_ID,
        client_secret=SPOTIFY_CLIENT_SECRET,
        redirect_uri=SPOTIFY_REDIRECT_URI,
        scope="user-modify-playback-state user-read-playback-state"
    ))

def get_apple_music_state():
    script = '''
    tell application "Music"
        if player state is playing then
            return "playing"
        else
            return "paused"
        end if
    end tell
    '''
    try:
        result = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
        return result.stdout.strip() == "playing"
    except:
        return None

def set_apple_music_state(play: bool):
    action = "play" if play else "pause"
    script = f'''
    tell application "Music"
        {action}
    end tell
    '''
    subprocess.run(["osascript", "-e", script], capture_output=True)

def mute_spotify():
    script = '''
    tell application "Spotify"
        set sound volume to 0
    end tell
    '''
    subprocess.run(["osascript", "-e", script], capture_output=True)

def get_spotify_state(sp):
    try:
        playback = sp.current_playback()
        if playback:
            return playback["is_playing"]
        return None
    except:
        return None

def main():
    print("Play/pause sync running.\n")
    print("→ Pause/play Apple Music → Spotify follows")
    print("→ Pause/play Spotify → Apple Music follows\n")

    sp = get_spotify()
    last_am = None
    last_sp = None
    ignore_am = False
    ignore_sp = False

    while True:
        am = get_apple_music_state()
        sp_state = get_spotify_state(sp)

        # Apple Music changed → sync Spotify
        if am is not None and am != last_am and not ignore_am:
            ignore_sp = True
            if am:
                devices = sp.devices()["devices"]
                if devices:
                    sp.start_playback(device_id=devices[0]["id"])
                    time.sleep(1)
                    mute_spotify()
                print("[Spotify] Resumed ← Apple Music resumed")
            else:
                sp.pause_playback()
                print("[Spotify] Paused ← Apple Music paused")
            last_am = am
            last_sp = am

        # Spotify changed → sync Apple Music
        elif sp_state is not None and sp_state != last_sp and not ignore_sp:
            ignore_am = True
            set_apple_music_state(sp_state)
            if sp_state:
                print("[Apple Music] Resumed ← Spotify resumed")
            else:
                print("[Apple Music] Paused ← Spotify paused")
            last_sp = sp_state
            last_am = sp_state

        else:
            ignore_am = False
            ignore_sp = False
            if am is not None:
                last_am = am
            if sp_state is not None:
                last_sp = sp_state

        time.sleep(POLL_INTERVAL)

if __name__ == "__main__":
    main()
