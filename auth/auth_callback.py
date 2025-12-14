import requests
from flask import request, Blueprint, redirect, url_for

from auth.auth_service import SpotifyAuthService
from auth.token_store import token_store

auth_blueprint = Blueprint('auth', __name__)
spotify_auth_service = SpotifyAuthService(token_store)

@auth_blueprint.route('/authcallback')
def authcallback():
    auth_code = request.args.get('code')
    if not auth_code:
        return "No auth code", 400

    token = spotify_auth_service.exchange_code_for_token(auth_code)

    headers = {
        "Authorization": f"Bearer {token.access_token}",
        "Accept": "application/json"
    }

    res = requests.get("https://api.spotify.com/v1/me", headers=headers)

    print("ME STATUS:", res.status_code)
    print("ME HEADERS:", res.headers)
    print("ME BODY:", res.text)

    res.raise_for_status()
    profile = res.json()
    spotify_user_id = profile["id"]

    # 🔹 Get Spotify user profile
    # headers = {"Authorization": f"Bearer {token.access_token}"}
    # profile = requests.get("https://api.spotify.com/v1/me", headers=headers).json()
    # spotify_user_id = profile["id"]

    # 🔹 Store token under *this user's ID*
    token_store.save(user_id=spotify_user_id, token=token)

    # 🔹 Redirect to playlist creation
    return redirect(url_for("api.create_playlist_for_user", user_id=spotify_user_id))
