# DBの操作（POST受け取り → DB保存 → レスポンス返す処理）をまとめるファイル

from sqlalchemy.orm import Session
import models
import schemas
import json

# === User CRUD  ===
def get_user_by_email(db: Session, email: str):
    """メールアドレスからユーザーを取得する"""
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate, hashed_password: str):
    """ハッシュ化されたパスワードを使って新規ユーザーを作成する"""
    db_user = models.User(email=user.email, hashed_password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


# === Recipe CRUD  ===
def get_user_recipes(db: Session, user_id:int):
    # 特定のユーザーIDに紐づくレシピの一覧を取得する
    return db.query(models.Recipe).filter(models.Recipe.user_id== user_id).all()

def create_user_recipes(db: Session, recipe: schemas.RecipeCreate, user_id:int):
    # Pydanticモデルのリストを辞書のリストに変換
    ingredients_dict_list = [ing.model_dump() for ing in recipe.ingredients]
    # 辞書のリストをJSON文字列に変換
    ingredients_json = json.dumps(ingredients_dict_list, ensure_ascii=False)

    # レシピをDBに保存
    db_recipe = models.Recipe(
        title=recipe.title,
        ingredients=ingredients_dict_list,
        instructions=recipe.instructions,
        user_id=user_id
    )
    db.add(db_recipe)
    db.commit()
    db.refresh(db_recipe)

    return db_recipe

def delete_user_recipes(db: Session, recipe_id:int, user_id:int):
    # レシピIDを指定して削除
    db_recipe = db.query(models.Recipe).filter(
        models.Recipe.id == recipe_id,
        models.Recipe.user_id == user_id
    ).first()

    if db_recipe:
        db.delete(db_recipe)
        db.commit()
        return db_recipe  
    return None