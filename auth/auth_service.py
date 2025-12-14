# This exchanges relevant codes/refresh tokens for bearer tokens
# This allows us to be able to authorise calls to Spotify later

import base64
import requests
from requests import HTTPError, RequestException

from auth.exceptions import SpotifyAuthError
from auth.i_auth_service import IAuthService
from auth.auth_token import AuthToken
from auth.auth_config import SPOTIFY_APP_CLIENT_ID, SPOTIFY_APP_CLIENT_SECRET, SPOTIFY_REDIRECT_URI


class SpotifyAuthService(IAuthService):
    # general URL to retrieve a Spotify auth token
    TOKEN_URL = "https://accounts.spotify.com/api/token"

    def __init__(self, token_store):
        self.client_id = SPOTIFY_APP_CLIENT_ID
        self.client_secret = SPOTIFY_APP_CLIENT_SECRET
        self.token_store = token_store

    def exchange_code_for_token(self, code: str):
        raw = f"{self.client_id}:{self.client_secret}".encode()
        auth_header = base64.b64encode(raw).decode()

        try:
            response = requests.post(
                self.TOKEN_URL,
                data={
                    "grant_type": "authorization_code",
                    "code": code,
                    "redirect_uri": SPOTIFY_REDIRECT_URI
                },
                headers={
                    "Authorization": f"Basic {auth_header}",
                    "Content-Type": "application/x-www-form-urlencoded"
                }
            )

            print("TOKEN STATUS:", response.status_code)
            print("TOKEN BODY:", response.text)

            response.raise_for_status()
            data = response.json()

            return AuthToken(
                access_token=data["access_token"],
                refresh_token=data["refresh_token"],
                expires_in=data["expires_in"]
            )

        except HTTPError as e:
            raise SpotifyAuthError("Spotify token exchange failed") from e
        except (KeyError, ValueError) as e:
            raise SpotifyAuthError("Invalid token response from Spotify") from e
        except RequestException as e:
            raise SpotifyAuthError("Network error talking to Spotify") from e



    def refresh_token(self, refresh_token: str):

        # POST request to exchange refresh token for new token
        try:
            response = requests.post(self.TOKEN_URL,
                                     data={"grant_type": "refresh_token",
                                           "refresh_token": refresh_token,
                                           "client_id": SPOTIFY_APP_CLIENT_ID},
                                     headers={"Content-Type": "application/x-www-form-urlencoded"})

            response.raise_for_status()
            data = response.json()

            # returns token
            return AuthToken(access_token=data["access_token"],
                             refresh_token=data["refresh_token"],
                             expires_in=data["expires_in"])

        except HTTPError as e:
            raise SpotifyAuthError("Spotify token refresh failed") from e
        except (KeyError, ValueError) as e:
            raise SpotifyAuthError("Invalid token response from Spotify") from e
        except RequestException as e:
            raise SpotifyAuthError("Network error talking to Spotify") from e