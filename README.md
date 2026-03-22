# 🎵 DualSync — Apple Music × Spotify Bridge

> Listen on Apple Music for lossless/Dolby quality.  
> Spotify mirrors silently in the background.  
> Your Wrapped stays accurate.

---

## The idea

Spotify has the best playlist ecosystem and Wrapped. Apple Music has lossless and Dolby Atmos audio. This tool bridges both — you listen on Apple Music, Spotify shadows every play silently so your stats stay intact.

---

## Platform support

| Feature | Windows | Mac |
|---------|---------|-----|
| Apple Music → Spotify song sync | ✅ | ✅ |
| Seek sync (scrub → both jump) | ❌ | ✅ |
| Play/pause sync | ⚠️ | ✅ |
| Auto-launch both apps | ✅ | ❌ |
| System tray icon | ✅ | ❌ |

---

## Get started

→ [Windows setup](windows/README.md)  
→ [Mac setup](mac/README.md)

---

## Spotify credentials (both platforms)

Both versions use the same Spotify Developer app.

1. Go to [developer.spotify.com/dashboard](https://developer.spotify.com/dashboard)
2. Create App → name anything → select **Web API**
3. Add redirect URI: `http://127.0.0.1:8888/callback`
4. Copy **Client ID** + **Client Secret**
5. Go to **User Management** → add your Spotify account email
6. Paste credentials into the scripts

> ⚠️ Never commit your Client Secret to GitHub.

---

## How the sync works

```
Apple Music playing "Halena - Harris Jayaraj"
             ↓
  Track detected (Windows Media API / AppleScript)
             ↓
     Title cleaned → "(From ...)" stripped
             ↓
   Spotify searched: "Halena Harris Jayaraj"
             ↓
      Spotify plays + gets muted instantly
             ↓
  You hear Apple Music. Spotify logs the play.
             ↓
              Wrapped ✓
```

---

## Author

**SK** — [github.com/Sk12x6](https://github.com/Sk12x6)
