# Provides base format for any auth service classes
from abc import ABC, abstractmethod

# general interface for defining auth services
class IAuthService(ABC):
    @abstractmethod
    # Implementations must handle exchange of an Oauth auth code for an access token on behalf of a user
    def exchange_code_for_token(self, code: str):
        # Exchange an oAuth auth code for an access token
        pass

    @abstractmethod
    def refresh_token(self, refresh_token: str):
        # Refresh an expired access token using a refresh token
        pass