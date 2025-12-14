import time

from auth.auth_token import AuthToken

def test_create_auth_token():
    # dummy token
    test_token = AuthToken(
        access_token='access123',
        refresh_token='refresh123',
        expires_in=3600,
    )
    # check that it creates Authtoken with correct attributes
    assert test_token.access_token == 'access123'
    assert test_token.refresh_token == 'refresh123'
    assert test_token.expires_at > time.time()

def test_is_expired_returns_false_for_fresh_token():
    # dummy token
    token = AuthToken(
        access_token='access123',
        refresh_token='refresh123',
        expires_in=120,
    )

    assert token.is_expired() is False

def test_is_expired_returns_true_for_old_token():
    # dummy token
    token = AuthToken(
        access_token='access123',
        refresh_token='refresh123',
        expires_in=5,
    )

    # waiting 10s so the expires at is in the past
    time.sleep(10)

    assert token.is_expired() is True

def test_is_expired_returns_true_for_almost_expired_token():
    # dummy token
    token = AuthToken(
        access_token='access123',
        refresh_token='refresh123',
        expires_in=20,
    )

    assert token.is_expired() is True