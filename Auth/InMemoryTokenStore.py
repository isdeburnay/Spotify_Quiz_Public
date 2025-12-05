# Defines how a token gets stored

from ITokenStore import ITokenStore

class InMemoryTokenStore(ITokenStore):
    def __init__(self):
        self._store = {}

    def save(self, user_id: str, token: str):
        self._store[user_id] = token

    def load(self, user_id: str):
        return self._store.get(user_id)