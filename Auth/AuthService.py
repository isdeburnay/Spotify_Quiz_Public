# This exchanges relevant codes/refresh tokens for bearer tokens
# This allows us to be able to authorise calls to Spotify later

import base64
import requests
from IAuthService import IAuthService
from AuthToken import AuthToken

class SpotifyAuthService(IAuthService):
    def __init__(self, client_id, client_secret, token_store):
        self.client_id = client_id
        self.client_secret = client_secret
        self.token_store = token_store

    def exchange_code_for_token(self, user_id: str, code: str):
        # sort different variables that will go into the POST request to get an access token from Spotify
        token_url = 'https://accounts.spotify.com/api/token'
        raw = f"{self.client_id}:{self.client_secret}".encode()
        auth_header = base64.b64encode(raw).decode()

        # POST request to get access token from Spotify
        response = requests.post(token_url,
                                 data={'grant_type': 'authorization_code',
                                       'code': code,
                                       'redirect_uri': 'http://127.0.0.1:5000/authcallback'},
                                 headers={'Authorization': f'Basic {auth_header}',
                                          'Content-Type': 'application/x-www-form-urlencoded'})

        data = response.json()

        # updating token against user
        self.token_store.save(user_id, data['access_token'])

        # will most likely amend what is getting returned as will make sense later what exactly we want it to return to the authcallback part
        return AuthToken(data['access_token'], data['refresh_token']), self.token_store.load(user_id)