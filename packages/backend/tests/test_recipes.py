from fastapi.testclient import TestClient
from main import app
from dependencies import get_current_user
import models

# --- 認証をモック化するための準備 ---
def override_get_current_user():
    # 実際にはDBから取得されるユーザーオブジェクトの代わり
    return models.User(id=1, email="test@example.com")

# get_current_userの依存関係を、偽物の関数で上書き
app.dependency_overrides[get_current_user] = override_get_current_user
# ------------------------------------


def test_create_recipe_success(client: TestClient):
    """認証済みユーザーがレシピを作成できること"""
    response = client.post(
        "/recipes/",
        json={
            "title": "テストレシピ", 
            "ingredients": ["テスト材料1", "テスト材料2"], # --- ← 文字列からリストに変更 ---
            "instructions": "テスト手順"
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "テストレシピ"
    # ingredientsがJSON文字列として保存されていることを確認
    import json
    assert data["ingredients"] == ["テスト材料1", "テスト材料2"]
    assert data["user_id"] == 1

def test_get_recipes_success(client: TestClient):
    """認証済みユーザーが自分のレシピ一覧を取得できること"""
    # レシピを作成
    client.post(
        "/recipes/", 
        json={
            "title": "テストレシピ", 
            "ingredients": ["テスト材料1", "テスト材料2"], # --- ← こちらもリストに変更 ---
            "instructions": "テスト手順"
        }
    )

    # レシピ一覧を取得
    response = client.get("/recipes/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["title"] == "テストレシピ"