from flask import Blueprint, render_template, request, redirect
import requests
from backend.repository.track_repository import TrackRepository
from backend.preference.preference_model import PreferenceModel
from backend.generator.playlist_generator import PlaylistGenerator
from auth.auth_utils import get_valid_spotify_access_token, redirect_spotify_link
from config.config import DB_CONFIG

# Create a blueprint for API-related routes
api_bp = Blueprint('api', __name__)

# Initialize backend objects
repo = TrackRepository(DB_CONFIG)
pref_model = PreferenceModel()
generator = PlaylistGenerator(repo, pref_model)

# Show playlist to the user, give them a button to add it to their Spotify account
@api_bp.route("/quiz-response", methods=["GET", "POST"])
def quiz_response():
    try:
        answers = [
            request.form.get(feature)
            for feature in pref_model.QUESTION_TO_FEATURE
        ]

        target_values = pref_model.to_target_values(answers)
        playlist = generator.generate_playlist(target_values, playlist_size=10)
        playlist_data = [{"artist_name": t.artist_name, "name": t.name, "score": t.score} for t in playlist.tracks]

        return render_template("playlist.html", playlist=playlist_data, link=redirect_spotify_link())

    except Exception:
        return render_template("playlist.html", playlist=None, error=True) # This error usually shows if there is a DB connection issue

# For the Spotify API, a playlist is created first and then tracks are added
# These are kept together in this route so the user doesn't need to click two buttons
@api_bp.route("/create-playlist/<user_id>")
def create_playlist_for_user(user_id):
    access_token = get_valid_spotify_access_token(user_id)

    tracks = repo.fetch_recommendations()
    uris = [f"spotify:track:{t.spotify_id}" for t in tracks]

    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }

    playlist_res = requests.post(
        f"https://api.spotify.com/v1/users/{user_id}/playlists", # Creates playlist in Spotify Account
        headers=headers,
        json={"name": "SongsFirstGirls Playlist", "public": False}
    )

    playlist_id = playlist_res.json()["id"]

    requests.post(
        f"https://api.spotify.com/v1/playlists/{playlist_id}/tracks", # Adds tracks to playlist
        headers=headers,
        json={"uris": uris} # IDs and URIs were used sort of interchangably in the Spotify API Docs
    )

    return redirect("/playlist-added?status=success")

# Will display a success message if the playlist is added to the Spotify account
# Will display a failure message if anything goes wrong
@api_bp.route("/playlist-added")
def playlist_added():
    status = request.args.get("status", "success")
    success = (status == "success")
    return render_template("playlist-added.html", success=success)