# Defines what a token must be able to do

from abc import ABC, abstractmethod
from AuthToken import AuthToken

class ITokenStore(ABC):
    @abstractmethod
    def save(self, user_id: str, token: AuthToken):
        pass

    @abstractmethod
    def load(self, user_id: str) -> AuthToken | None:
        pass