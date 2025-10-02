from fastapi.testclient import TestClient
from pytest import MonkeyPatch

from main import app
from services.recipe_service import RecipeGenerator

client = TestClient(app)

def test_generate_recipe_success(monkeypatch: MonkeyPatch):
    """AIレシピ生成エンドポイントが正常に動作すること"""

    # --- AI呼び出しのモック化 ---
    # 目的: 実際にOpenAIのAPIを呼ばずに、ダミーの応答を返すようにする
    
    # ダミーのAIレスポンス（JSON文字列）
    mock_ai_response = """
    {
      "title": "モック・トマトパスタ",
      "ingredients": [
        {"name": "パスタ", "amount": 100, "unit": "g"},
        {"name": "トマト", "amount": 1, "unit": "個"}
      ],
      "steps": ["パスタを茹でる", "トマトを炒める", "混ぜる"],
      "time_minutes": 15,
      "difficulty": "easy",
      "nutrition": {"calories": 350, "protein_g": 12, "fat_g": 5, "carbs_g": 65}
    }
    """

    # RecipeGeneratorクラスの_with_openaiメソッドを、常にダミー応答を返す関数に置き換える
    def mock_generate(*args, **kwargs):
        import json
        return json.loads(mock_ai_response)

    monkeypatch.setattr(RecipeGenerator, "_with_openai", mock_generate)
    # --------------------------

    # --- テストの実行 ---
    # APIエンドポイントにリクエストを送信
    response = client.post(
        "/recipes/generate-recipe",
        json={"ingredients": ["パスタ", "トマト"]},
    )

    # --- 結果の検証 ---
    assert response.status_code == 200
    data = response.json()
    
    # レスポンスに必要なキーが含まれているかを確認
    assert "provider" in data
    assert "recipe" in data
    assert data["recipe"]["title"] == "モック・トマトパスタ"
    assert len(data["recipe"]["ingredients"]) == 2