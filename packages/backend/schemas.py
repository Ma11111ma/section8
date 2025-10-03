# packages/backend/schemas.py
# POSTで受け取るデータやレスポンスの型を定義するファイル

from pydantic import BaseModel, EmailStr, ConfigDict, field_validator
from datetime import datetime
from typing import List

# --- Recipe Schemas ---
class Ingredient(BaseModel):
    name: str
    amount: float
    unit: str

# --- Recipe Schemas ---
class RecipeBase(BaseModel):
    title: str
    ingredients: List[Ingredient]
    instructions: str

class RecipeCreate(RecipeBase):
    pass

class Recipe(RecipeBase):
    id: int
    user_id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

# --- User Schemas ---
class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    created_at: datetime
    recipes: List[Recipe] = [] # ユーザーが持つレシピのリスト

    model_config = ConfigDict(from_attributes=True)