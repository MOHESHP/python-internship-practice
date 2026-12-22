def test_register_user(client):
    response = client.post(
        "/auth/register",
        json={
            "username": "testuser",
            "password": "testpassword123",
        },
    )

    assert response.status_code == 200
    assert response.json()["username"] == "testuser"
    assert "hashed_password" not in response.json()


def test_register_duplicate_user(client):
    user_data = {
        "username": "testuser",
        "password": "testpassword123",
    }

    client.post("/auth/register", json=user_data)
    response = client.post("/auth/register", json=user_data)

    assert response.status_code == 409


def test_login_user(client):
    client.post(
        "/auth/register",
        json={
            "username": "testuser",
            "password": "testpassword123",
        },
    )

    response = client.post(
        "/auth/login",
        data={
            "username": "testuser",
            "password": "testpassword123",
        },
    )

    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"


def test_login_wrong_password(client):
    client.post(
        "/auth/register",
        json={
            "username": "testuser",
            "password": "testpassword123",
        },
    )

    response = client.post(
        "/auth/login",
        data={
            "username": "testuser",
            "password": "wrongpassword",
        },
    )

    assert response.status_code == 401


def test_profile_without_token(client):
    response = client.get("/protected/profile")

    assert response.status_code == 401


def test_profile_with_valid_token(client):
    client.post(
        "/auth/register",
        json={
            "username": "testuser",
            "password": "testpassword123",
        },
    )

    login_response = client.post(
        "/auth/login",
        data={
            "username": "testuser",
            "password": "testpassword123",
        },
    )

    token = login_response.json()["access_token"]

    response = client.get(
        "/protected/profile",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    assert response.json()["username"] == "testuser"


def test_non_admin_cannot_access_admin_endpoint(client):
    client.post(
        "/auth/register",
        json={
            "username": "normaluser",
            "password": "testpassword123",
        },
    )

    login_response = client.post(
        "/auth/login",
        data={
            "username": "normaluser",
            "password": "testpassword123",
        },
    )

    token = login_response.json()["access_token"]

    response = client.get(
        "/protected/admin",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 403


def test_admin_can_access_admin_endpoint(client, db_session):
    from app.core.security import hash_password
    from app.models import User

    admin = User(
        username="adminuser",
        hashed_password=hash_password("adminpassword123"),
        role="admin",
    )

    db_session.add(admin)
    db_session.commit()

    login_response = client.post(
        "/auth/login",
        data={
            "username": "adminuser",
            "password": "adminpassword123",
        },
    )

    token = login_response.json()["access_token"]

    response = client.get(
        "/protected/admin",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    assert response.json()["username"] == "adminuser"
    assert response.json()["role"] == "admin"
