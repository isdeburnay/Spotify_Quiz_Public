import pytest
from flask import Flask
from app import auth_blueprint, api_bp

@pytest.fixture
def app():
    app = Flask(__name__)
    app.register_blueprint(auth_blueprint)
    app.register_blueprint(api_bp)
    return app

@pytest.fixture
def client(app):
    return app.test_client()