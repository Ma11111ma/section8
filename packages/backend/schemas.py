# packages/backend/schemas.py
# POSTで受け取るデータやレスポンスの型を定義するファイル

from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import List

# --- Recipe Schemas ---
class RecipeBase(BaseModel):
    title: str
    ingredients: List[str]
    instructions: str

    model_config = {"from_attributes": True}

class RecipeCreate(RecipeBase):
    pass

class Recipe(RecipeBase):
    id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True

# --- User Schemas ---
class UserBase(BaseModel):
    email: EmailStr

    model_config = {"from_attributes": True}

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    created_at: datetime
    recipes: List[Recipe] = [] # ユーザーが持つレシピのリスト

    class Config:
        from_attributes = True