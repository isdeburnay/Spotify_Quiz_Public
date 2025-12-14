import pytest

from auth.i_auth_service import IAuthService

# testing that it can't be instantiated like a normal class as it is instead am abstract class
def test_IAuthService_cannot_be_instantiated():
    with pytest.raises(TypeError):
        IAuthService()