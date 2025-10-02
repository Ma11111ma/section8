# packages/backend/routers/recipes.py
from fastapi import APIRouter, HTTPException, Depends, status
from pydantic import BaseModel
from typing import Optional, Dict, List
from services.recipe_service import RecipeGenerator
from sqlalchemy.orm import Session 

import crud
import models
import schemas
from database import get_session
from dependencies import get_current_user
from services.recipe_service import RecipeGenerator, GenerateResult

router = APIRouter(
    prefix="/recipes",
    tags=["recipes"],
    )

class IngredientsRequest(BaseModel):
    ingredients: List[str]
    constraints: Optional[Dict] = None

@router.post("/generate-recipe")
def generate_recipe(body: IngredientsRequest):
    try:
        res = RecipeGenerator().generate_from_ingredients(body.ingredients, body.constraints or {})
        return {"provider": res.provider, "recipe": res.recipe.model_dump()}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/", response_model = schemas.Recipe, status_code=status.HTTP_201_CREATED)
def create_recipe(
    recipe: schemas.RecipeCreate,
    db: Session = Depends(get_session),
    current_user: models.User = Depends(get_current_user)
):
    # レシピ保存用エンドポイント　POST/recipes(要認証)
    return crud.create_user_recipes(db=db, recipe=recipe, user_id=current_user.id)

@router.get("/", response_model = List[schemas.Recipe])
def read_recipes(
    db:Session = Depends(get_session),
    current_user: models.User = Depends(get_current_user)
):
    # 保存済みレシピ一覧取得用エンドポイント　GET/recipes(要認証)
    return crud.get_user_recipes(db=db, user_id=current_user.id)

@router.delete("/{recipe_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user_recipes(
    recipe_id:int,
    db:Session = Depends(get_session),
    current_user: models.User= Depends(get_current_user)
):
    # レシピ削除用エンドポイント　DELETE/recipes/{id}(要認証)
    deleted_recipe = crud.delete_user_recipes(db=db, recipe_id=recipe_id, user_id=current_user.id)
    if not deleted_recipe:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="レシピが見つからないか、削除権限がありません"
        )
        return