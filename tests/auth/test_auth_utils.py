from unittest.mock import Mock, patch
import pytest
from urllib.parse import urlparse, parse_qs

from auth.auth_utils import get_valid_spotify_access_token, redirect_spotify_link, SCOPES, SPOTIFY_AUTH_URL
from auth.exceptions import AuthenticationRequiredError
from auth.auth_config import SPOTIFY_APP_CLIENT_ID, SPOTIFY_REDIRECT_URI

def test_get_valid_spotify_access_token_raises_exception_if_no_token():
    with patch('auth.auth_utils.token_store') as mock_token_store:
        # simulates no token being retrieved
        mock_token_store.load.return_value = None

        # check it throws the exception as expected
        with pytest.raises(AuthenticationRequiredError):
            get_valid_spotify_access_token(user_id='user1')

def test_get_valid_spotify_access_token_returns_existing_token():
    # mock data
    mock_token = Mock()
    mock_token.access_token = 'existing_access_token'
    mock_token.is_expired.return_value = False
    mock_token.user_id = 'user2'

    with patch('auth.auth_utils.token_store') as mock_token_store:
        # assign mock data
        mock_token_store.load.return_value = mock_token

        # simulate retrieving a valid access token
        access_token = get_valid_spotify_access_token(user_id='user2')

        # check that it returns expected access token
        assert access_token == 'existing_access_token'
        mock_token.is_expired.assert_called_once()
        # ensures that because it was not expired that it doesn't try and get and save a new token
        mock_token_store.save.assert_not_called()

def test_get_valid_spotify_access_token_refreshes_expired_token():
    # mock data
    expired_token = Mock()
    expired_token.refresh_token = 'refresh_token'
    expired_token.is_expired.return_value = True
    expired_token.user_id = 'user3'

    new_token = Mock()
    new_token.access_token = 'new_access_token'

    with patch('auth.auth_utils.token_store') as mock_token_store, \
        patch('auth.auth_utils.spotify_auth_service') as mock_auth_service:

        # assignment of mock data
        mock_token_store.load.return_value = expired_token
        mock_auth_service.refresh_token.return_value = new_token

        access_token = get_valid_spotify_access_token(user_id='user3')

        assert access_token == 'new_access_token'
        # check that we do get a new token using the refresh token as the previous token was expired
        mock_auth_service.refresh_token.assert_called_once_with('refresh_token')
        # test that it does save a new token against the correct user
        mock_token_store.save.assert_called_once_with(
            user_id='user3',
            token=new_token
        )

def test_redirect_spotify_link_returns_string():
    url = redirect_spotify_link()

    # check that it returns a string starting with the spotify.com/authorize url
    assert isinstance(url, str)
    assert url.startswith('https://accounts.spotify.com/authorize')

def test_redirect_spotify_link_contains_required_params():
    url = redirect_spotify_link()

    parsed = urlparse(url)
    params = parse_qs(parsed.query)

    # check that the params have been passed into the URL as expected
    assert params['client_id'][0] == SPOTIFY_APP_CLIENT_ID
    assert params['response_type'][0] == 'code'
    assert params['redirect_uri'][0] == SPOTIFY_REDIRECT_URI
    assert params['show_dialog'][0]== 'true'

def test_redirect_spotify_link_scope_param():
    url = redirect_spotify_link()

    parsed = urlparse(url)
    params = parse_qs(parsed.query)

    # check that the scope param joins correctly and is passed correctly as a param
    expected_scope = ' '.join(SCOPES)
    assert params['scope'][0] == expected_scope
