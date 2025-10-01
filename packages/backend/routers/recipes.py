# packages/backend/routers/recipes.py
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, Dict, List
from services.recipe_service import RecipeGenerator

router = APIRouter(tags=["recipes"])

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
