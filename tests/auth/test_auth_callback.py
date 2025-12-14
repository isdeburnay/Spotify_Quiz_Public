from unittest.mock import Mock, patch

def test_authcallback_returns_400_if_no_code(client):
    # passing no code
    response = client.get('/authcallback')

    # check returns correct response
    assert response.status_code == 400
    assert response.data.decode() == 'No auth code'

def test_authcallback_successful_flow(client):#

    # mock data
    mock_token = Mock()
    mock_token.access_token = 'access_token123'

    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {'id': 'spotify_user_1'}
    mock_response.raise_for_status.return_value = None


    with patch('auth.auth_callback.spotify_auth_service') as mock_auth_service, \
        patch('auth.auth_callback.requests.get') as mock_requests_get, \
        patch('auth.auth_callback.token_store') as mock_token_store:

        # mock data assignment
        mock_auth_service.exchange_code_for_token.return_value = mock_token
        mock_requests_get.return_value = mock_response

        response = client.get('/authcallback?code=auth_code_123')

        # 302 is the status code that gets thrown if flask can find and redirect to the route provided
        assert response.status_code == 302
        assert 'spotify_user_1' in response.location

        # check that it passes the code as expected to retrieve the token
        mock_auth_service.exchange_code_for_token.assert_called_once_with('auth_code_123')

        # check that it does the correct call to retrieve the user
        mock_requests_get.assert_called_once_with(
            'https://api.spotify.com/v1/me',
            headers={
                'Authorization': 'Bearer access_token123',
                'Accept': 'application/json'
            }
        )

        # check that it saves the token with the correct Spotify user id
        mock_token_store.save.assert_called_once_with(
            user_id='spotify_user_1',
            token=mock_token
        )