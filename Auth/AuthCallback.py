#This is where we will listen out from Spotify after a user has logged into their Spotify account
from flask import Flask, request
from AuthService import SpotifyAuthService
from AuthConfig import SPOTIFY_APP_CLIENT_SECRET, SPOTIFY_APP_CLIENT_ID, DEFAULT_USER_ID
from InMemoryTokenStore import InMemoryTokenStore

app = Flask(__name__)

token_store = InMemoryTokenStore()

auth_service = SpotifyAuthService(
    client_id=SPOTIFY_APP_CLIENT_ID,
    client_secret=SPOTIFY_APP_CLIENT_SECRET,
    token_store=token_store
)

#AUTHCALLBACK
@app.route('/authcallback', methods=['GET'])
def authcallback():
    auth_code = request.args.get('code')
    print("Auth code received")

    token = auth_service.exchange_code_for_token(code=auth_code, user_id=DEFAULT_USER_ID)
    print(token)
    if auth_code is None:
        return "No auth code parameter received", 400

    return "Auth code received", 200


if __name__ == "__main__":
    app.run(debug=True)