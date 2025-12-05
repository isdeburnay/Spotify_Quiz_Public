#This will be moved into relevant logic file once made
from AuthConfig import SPOTIFY_APP_CLIENT_ID
'''

User's click on button that takes them to a specific URL
They log in
Sends them back to a redirect you defined in first request
From that you can then take the auth code they give you
Then you use that auth code along w client ID and secret etc. to do a POST to spotify to get bearer tokens
Need to store access token, and refresh token (though will be another feature to implement refreshing of access tokens)

'''
print('To add this playlist to your Spotify account click the following link where you will be redirected to login in to your Spotify account')
print(f"https://accounts.spotify.com/en/authorize?client_id={SPOTIFY_APP_CLIENT_ID}&response_type=code&redirect_uri=http://127.0.0.1:5000/authcallback")