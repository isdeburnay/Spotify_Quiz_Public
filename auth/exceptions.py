# custom exceptions

class AuthenticationRequiredError(Exception):
     # We don't have a valid token
    pass

class SpotifyAuthError(Exception):
     pass
