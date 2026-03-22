import time
import asyncio
import re
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from pycaw.pycaw import AudioUtilities, ISimpleAudioVolume
from winsdk.windows.media.control import GlobalSystemMediaTransportControlsSessionManager as MediaManager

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

async def get_apple_music_track():
    try:
        sessions = await MediaManager.request_async()
        current = sessions.get_current_session()
        if current:
            info = await current.try_get_media_properties_async()
            title = info.title.strip()
            artist = info.artist.split('—')[0].strip()
            return title, artist
        return None, None
    except:
        return None, None

def clean_title(title):
    title = re.sub(r'\(.*?\)', '', title)
    title = re.sub(r'\[.*?\]', '', title)
    return title.strip()

def mute_spotify():
    sessions = AudioUtilities.GetAllSessions()
    for session in sessions:
        if session.Process and "Spotify" in session.Process.name():
            volume = session._ctl.QueryInterface(ISimpleAudioVolume)
            volume.SetMasterVolume(0.0, None)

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
        title, artist = asyncio.run(get_apple_music_track())
        if title and title != last_track:
            print(f"[Apple Music] Detected: {title} — {artist}")
            play_on_spotify(sp, title, artist)
            last_track = title
        time.sleep(POLL_INTERVAL)

if __name__ == "__main__":
    main()
