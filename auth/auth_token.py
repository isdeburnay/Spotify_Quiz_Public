# AuthToken Class
import time

class AuthToken:
    def __init__(self, access_token: str, refresh_token: str, expires_in: int):
        self.access_token = access_token
        self.refresh_token = refresh_token
        self.expires_at = time.time() + expires_in

    def is_expired(self) -> bool:
        """
            added a 30s buffer, so that bearer tokens don't expire just before/during the request
            would have done a longer buffer but if you request a token using a refresh token
            and your other token hasn't expired yet, then you won't get a new token
        """
        return time.time() > (self.expires_at - 30)