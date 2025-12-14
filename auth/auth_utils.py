# used for auth helper functions
from urllib.parse import urlencode

from auth.auth_service import SpotifyAuthService
from auth.exceptions import AuthenticationRequiredError
from auth.token_store import token_store
from auth.auth_config import SPOTIFY_APP_CLIENT_ID, SPOTIFY_REDIRECT_URI

SPOTIFY_AUTH_URL = "https://accounts.spotify.com/authorize"

spotify_auth_service = SpotifyAuthService(
    token_store=token_store
)

# function to return a valid spotify access token
def get_valid_spotify_access_token(user_id: str):
    # load existing token
    token = token_store.load(user_id=user_id)

    if not token:
        raise AuthenticationRequiredError('User has not authenticated with Spotify')

    if token.is_expired():
        new_token = spotify_auth_service.refresh_token(token.refresh_token)
        token_store.save(user_id=user_id, token=new_token)
        return new_token.access_token

    return token.access_token

SCOPES = [
    "playlist-modify-private",
    "playlist-modify-public",
    "user-read-private"
]

def redirect_spotify_link():
    params = {
        "client_id": SPOTIFY_APP_CLIENT_ID,
        "response_type": "code",
        "redirect_uri": SPOTIFY_REDIRECT_URI,
        "scope": " ".join(SCOPES),
        "show_dialog": "true"
    }
    return f"{SPOTIFY_AUTH_URL}?{urlencode(params)}"