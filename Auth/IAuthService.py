# Provides base format for any auth service classes

from abc import ABC, abstractmethod
from AuthToken import AuthToken

class IAuthService(ABC):
    @abstractmethod
    def exchange_code_for_token(self, user_id: str, code: str):
        pass
