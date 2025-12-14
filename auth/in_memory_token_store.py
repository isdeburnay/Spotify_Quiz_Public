# Defines how a token gets stored
from typing import TypeVar, Generic

from auth.i_token_store import ITokenStore

T = TypeVar('T')

# stores/retrieves token against a user in memory
class InMemoryTokenStore(ITokenStore[T], Generic[T]):
    def __init__(self):
        self._store: dict[str, T] = {}

    def save(self, user_id: str, token: T) -> None:
        # store a token against a user
        self._store[user_id] = token

    def load(self, user_id: str) -> T | None:
        # load a token against a user
        return self._store.get(user_id)