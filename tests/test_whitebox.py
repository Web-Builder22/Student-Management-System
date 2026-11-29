import pytest
import app as application


class FakeCursor:

    def __init__(self, user=None):
        self.user = user
        self.closed = False

    def execute(self, query, params):
        pass

    def fetchone(self):
        return self.user

    def close(self):
        self.closed = True


class FakeConnection:

    def __init__(self, user=None):
        self.cursor_object = FakeCursor(user)

    def cursor(self):
        return self.cursor_object


@pytest.fixture
def client():
    application.app.config["TESTING"] = True
    application.app.config["SECRET_KEY"] = "test-secret"

    with application.app.test_client() as client:
        yield client


def test_WB01_already_logged_in(client):

    with client.session_transaction() as session:
        session["user_id"] = 1

    response = client.get("/login")

    assert response.status_code == 302
    assert response.location.endswith("/students")


def test_WB02_get_login_page(client):

    response = client.get("/login")

    assert response.status_code == 200
    assert b"login" in response.data.lower()


def test_WB03_user_not_found(client, monkeypatch):

    connection = FakeConnection(user=None)

    monkeypatch.setattr(
        application.mysql,
        "get_db",
        lambda: connection
    )

    response = client.post(
        "/login",
        data={
            "email": "unknown@example.com",
            "password": "password123"
        }
    )

    assert response.status_code == 302
    assert response.location.endswith("/login")


def test_WB04_wrong_password(client, monkeypatch):

    user = {
        "id": 1,
        "username": "Haider",
        "password": "hashed_password"
    }

    connection = FakeConnection(user=user)

    monkeypatch.setattr(
        application.mysql,
        "get_db",
        lambda: connection
    )

    monkeypatch.setattr(
        application,
        "check_password_hash",
        lambda stored, entered: False
    )

    response = client.post(
        "/login",
        data={
            "email": "haider@example.com",
            "password": "wrongpassword"
        }
    )

    assert response.status_code == 302
    assert response.location.endswith("/login")


def test_WB05_successful_login(client, monkeypatch):

    user = {
        "id": 1,
        "username": "Haider",
        "password": "hashed_password"
    }

    connection = FakeConnection(user=user)

    monkeypatch.setattr(
        application.mysql,
        "get_db",
        lambda: connection
    )

    monkeypatch.setattr(
        application,
        "check_password_hash",
        lambda stored, entered: True
    )

    response = client.post(
        "/login",
        data={
            "email": "haider@example.com",
            "password": "correctpassword"
        }
    )

    assert response.status_code == 302
    assert response.location.endswith("/students")

    with client.session_transaction() as session:
        assert session["user_id"] == 1
        assert session["username"] == "Haider"