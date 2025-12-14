from auth.in_memory_token_store import InMemoryTokenStore
from auth.auth_token import AuthToken

token_store: InMemoryTokenStore[AuthToken] = InMemoryTokenStore()
