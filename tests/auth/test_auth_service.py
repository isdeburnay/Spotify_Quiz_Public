import pytest
from unittest.mock import Mock, patch
from requests import HTTPError, RequestException
import time

from auth.auth_service import SpotifyAuthService
from auth.auth_token import AuthToken
from auth.exceptions import SpotifyAuthError

def test_exchange_code_for_token_success():
    # mock data
    mock_response = Mock()
    # should pass raise for status check in the exchange code for token function
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "access_token": "access_token",
        "refresh_token": "refresh_token",
        "expires_in": 3600,
    }
    mock_response.raise_for_status.return_value = None

    with patch("auth.auth_service.requests.post") as mock_post:
        # assign mock data
        mock_post.return_value = mock_response

        service = SpotifyAuthService(token_store=Mock())
        token = service.exchange_code_for_token("auth_code")

        # check AuthToken created as expected
        assert isinstance(token, AuthToken)
        assert token.access_token == "access_token"
        assert token.refresh_token == "refresh_token"
        assert token.expires_at > time.time()

        # check that the post is only done once to Spotify
        mock_post.assert_called_once()

def test_exchange_code_for_token_http_error():
    mock_response = Mock()
    mock_response.raise_for_status.side_effect = HTTPError("401 Client Error")

    with patch("auth.auth_service.requests.post") as mock_post:
        mock_post.return_value = mock_response

        service = SpotifyAuthService(token_store=Mock())

        with pytest.raises(SpotifyAuthError) as exc:
            service.exchange_code_for_token("bad_code")

        assert "Spotify token exchange failed" in str(exc.value)

def test_exchange_code_for_token_invalid_response():
    mock_response = Mock()
    mock_response.raise_for_status.return_value = None
    mock_response.json.return_value = {
        "access_token": "access_token",
    }

    with patch("auth.auth_service.requests.post") as mock_post:
        mock_post.return_value = mock_response

        service = SpotifyAuthService(token_store=Mock())

        with pytest.raises(SpotifyAuthError) as exc:
            service.exchange_code_for_token("auth_code")

        assert "Invalid token response from Spotify" in str(exc.value)

def test_refresh_token_success():
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "access_token": "access_token",
        "refresh_token": "new_refresh_token",
        "expires_in": 3600,
    }
    mock_response.raise_for_status.return_value = None

    with patch("auth.auth_service.requests.post") as mock_post:
        mock_post.return_value = mock_response

        service = SpotifyAuthService(token_store=Mock())
        token = service.refresh_token("refresh_token")

        assert isinstance(token, AuthToken)
        assert token.access_token == "access_token"
        assert token.refresh_token == "new_refresh_token"
        assert token.expires_at > time.time()

def test_refresh_token_http_error():
    mock_response = Mock()
    mock_response.raise_for_status.side_effect = HTTPError("401 Client Error")

    with patch("auth.auth_service.requests.post") as mock_post:
        mock_post.return_value = mock_response

        service = SpotifyAuthService(token_store=Mock())

        with pytest.raises(SpotifyAuthError) as exc:
            service.refresh_token("refresh_token")

        assert "Spotify token refresh failed" in str(exc.value)