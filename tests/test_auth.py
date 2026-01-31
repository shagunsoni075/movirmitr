import pytest
from app import create_app
from app.extensions import db


@pytest.fixture
def client():
    app = create_app()
    app.config.update({
        'TESTING': True,
        'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:',
        'WTF_CSRF_ENABLED': False,
    })
    with app.app_context():
        db.drop_all(); db.create_all()
        yield app.test_client()


def test_register_and_login(client):
    rv = client.post('/auth/register', data={'email': 'tester@example.com', 'password': 'password123', 'confirm': 'password123'}, follow_redirects=True)
    assert b'Account created' in rv.data

    rv = client.post('/auth/login', data={'email': 'tester@example.com', 'password': 'password123'}, follow_redirects=True)
    assert b'Logged in successfully' in rv.data
