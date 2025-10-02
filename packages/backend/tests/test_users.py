from fastapi.testclient import TestClient

def test_create_user_success(client: TestClient):
    """ユーザー新規登録が成功すること"""
    response = client.post(
        "/users/register",
        json={"email": "test@example.com", "password": "password123"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == "test@example.com"
    assert "id" in data
    assert "hashed_password" not in data


def test_create_user_duplicate_email(client: TestClient):
    """重複したメールアドレスで登録すると400エラーになること"""
    client.post("/users/register", json={"email": "test@example.com", "password": "password123"})
    response = client.post(
        "/users/register",
        json={"email": "test@example.com", "password": "password456"},
    )
    assert response.status_code == 400
    assert response.json()["detail"] == "このメールアドレスはすでに使用されています"


def test_login_success(client: TestClient):
    """正しい情報でログインが成功し、トークンが返されること"""
    # まずユーザーを作成
    client.post("/users/register", json={"email": "test@example.com", "password": "password123"})
    
    # ログイン
    response = client.post(
        "/users/login",
        data={"username": "test@example.com", "password": "password123"},
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"