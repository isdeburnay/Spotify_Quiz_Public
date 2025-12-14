import pytest

from auth.i_token_store import ITokenStore

# testing that it can't be instantiated like a normal class as it is instead am abstract class
def test_ITokenSTore_cannot_be_instantiated():
    with pytest.raises(TypeError):
        ITokenStore()