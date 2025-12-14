# Defines what a token must be able to do
from abc import ABC, abstractmethod
from typing import TypeVar, Generic

T = TypeVar('T')

class ITokenStore(ABC, Generic[T]):
    @abstractmethod
    def save(self, user_id: str, token: T):
        # save a new token against a user
        pass

    @abstractmethod
    def load(self, user_id: str) -> T | None:
        # retrieve a token against a user
        pass