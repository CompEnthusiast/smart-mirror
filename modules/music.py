import spotipy
from spotipy.oauth2 import SpotifyOAuth
import pywhatkit as kit
import random
import time

# ---------- Spotify Setup ----------
scope = "user-read-currently-playing"
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id="ab7a15af10a743bfb2edd0b41b6be0e7",
    client_secret="8ef05b849bef482f87306453c5feae19",
    redirect_uri="http://127.0.0.1:8080/callback",
    scope=scope
))

# ---------- Spotify Song Suggestion ----------
def get_song_for_emotion(emotion):
    mood_map = {
        "happy": "party",
        "sad": "chill",
        "angry": "rock",
        "surprise": "pop",
        "neutral": "acoustic",
        "fear": "relax"
    }

    mood = mood_map.get(emotion, "pop")
    results = sp.search(q=mood, limit=5, type="track")
    tracks = results["tracks"]["items"]

    if tracks:
        song = random.choice(tracks)
        song_name = song["name"]
        artist = song["artists"][0]["name"]
        duration_ms = song["duration_ms"]  # duration in milliseconds
        full_name = f"{song_name} by {artist}"
        print("Recommended song:", full_name)
        return full_name, duration_ms
    else:
        print("No songs found")
        return None, 0

# ---------- Play Song on YouTube ----------
def play_song_youtube(song_name, duration_ms):
    if song_name:
        print("Playing on YouTube:", song_name)
        kit.playonyt(song_name)
        # Wait for the song duration (converted to seconds)
        time.sleep(duration_ms / 1000)
    else:
        print("No song to play.")

# ---------- Main ----------
if __name__ == "__main__":
    emotions = ["happy", "sad", "angry"]  # You can add more
    for emotion in emotions:
        song, duration = get_song_for_emotion(emotion)
        play_song_youtube(song, duration)
