from auth.in_memory_token_store import InMemoryTokenStore

def test_save_and_load_of_same_token():
    store = InMemoryTokenStore()

    # save a
    store.save('username1', 'token1')

    token_retrieved = store.load('username1')

    assert token_retrieved == 'token1'

def test_loading_of_token_for_unknown_user_returns_none():
    store = InMemoryTokenStore()

    result = store.load('username2')

    assert result is None

def test_saving_of_new_token_against_user_overwrites_existing_token():
    store = InMemoryTokenStore()

    store.save('username3', 'token1')
    store.save('username3', 'token2')

    result = store.load('username3')

    assert result == 'token2'

def test_store_instances_are_isolated():
    store1 = InMemoryTokenStore()
    store2 = InMemoryTokenStore()

    store1.save('username4', 'token1')

    assert store2.load('username4') is None
    assert store1.load('username4') == 'token1'