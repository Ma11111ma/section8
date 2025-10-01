# packages/backend/services/recipe_service.py
from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Literal, Optional

from config import settings
from pydantic import BaseModel, Field, ConfigDict

# ---- inline schema (Pydantic v2) ----
class IngredientItem(BaseModel):
    name: str
    amount: float = Field(..., ge=0)
    unit: str

class Nutrition(BaseModel):
    calories: int = Field(..., ge=0)
    protein_g: float = Field(..., ge=0)
    fat_g: float = Field(..., ge=0)
    carbs_g: float = Field(..., ge=0)

class AIRecipe(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    title: str
    ingredients: list[IngredientItem]
    steps: list[str]
    time_minutes: int = Field(..., ge=0)
    difficulty: Literal["easy", "medium", "hard"]
    nutrition: Nutrition

# ---- prompt ----
def build_prompt(ingredients: list[str], constraints: dict | None) -> str:
    return (
        "You are a professional chef and nutritionist.\n"
        "Return ONLY valid JSON with fields:\n"
        "title (string),\n"
        "ingredients (array of {name, amount, unit}),\n"
        "steps (array of strings),\n"
        "time_minutes (integer),\n"
        "difficulty (one of: easy, medium, hard),\n"
        "nutrition ({calories, protein_g, fat_g, carbs_g}).\n"
        f"Available ingredients: {ingredients}.\n"
        f"Constraints: {constraints or {}}.\n"
    )

# ---- implementation ----
Provider = Literal["openai", "gemini", "mock"]

@dataclass
class GenerateResult:
    provider: Provider
    recipe: AIRecipe

class RecipeGenerator:
    def __init__(self):
        self.provider: Provider = (settings.AI_PROVIDER or "mock").lower()  # auto|openai|gemini|mock

    def generate_from_ingredients(
        self, ingredients: list[str], constraints: Optional[dict] = None
    ) -> GenerateResult:
        order: list[Provider]
        if self.provider == "auto":
            order = ["openai", "gemini", "mock"]
        elif self.provider in ("openai", "gemini"):
            order = [self.provider, "mock"]
        else:
            order = ["mock"]

        last_err: Optional[Exception] = None
        for p in order:
            try:
                data = self._generate_with(p, ingredients, constraints)
                recipe = AIRecipe(**data)  # validate strictly
                return GenerateResult(provider=p, recipe=recipe)
            except Exception as e:
                last_err = e
        raise last_err if last_err else RuntimeError("generation failed")

    def _generate_with(self, p: Provider, ingredients: list[str], constraints: dict | None) -> dict:
        if p == "openai":
            return self._with_openai(ingredients, constraints)
        if p == "gemini":
            return self._with_gemini(ingredients, constraints)
        return self._with_mock()

    def _with_openai(self, ingredients: list[str], constraints: dict | None) -> dict:
        from openai import OpenAI
        if not settings.OPENAI_API_KEY:
            raise RuntimeError("OPENAI_API_KEY is not set")
        client = OpenAI(api_key=settings.OPENAI_API_KEY)
        prompt = build_prompt(ingredients, constraints)
        resp = client.responses.create(
            model=settings.OPENAI_MODEL,
            input=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"},
            temperature=0.3,
        )
        text = getattr(resp, "output_text", None) or str(resp)
        return json.loads(text)

    def _with_gemini(self, ingredients: list[str], constraints: dict | None) -> dict:
        from google import genai
        from google.genai import types
        if not settings.GEMINI_API_KEY:
            raise RuntimeError("GEMINI_API_KEY is not set")
        client = genai.Client(api_key=settings.GEMINI_API_KEY)
        prompt = build_prompt(ingredients, constraints)
        resp = client.models.generate_content(
            model=settings.GEMINI_MODEL,
            contents=[prompt],
            config=types.GenerateContentConfig(response_mime_type="application/json"),
        )
        return json.loads(resp.text)

    @staticmethod
    def _with_mock() -> dict:
        return {
            "title": "Tomato & Tuna Omelette",
            "ingredients": [
                {"name": "egg", "amount": 3, "unit": "pcs"},
                {"name": "tomato", "amount": 1, "unit": "pc"},
                {"name": "canned tuna", "amount": 80, "unit": "g"},
            ],
            "steps": ["Beat eggs", "Chop tomato", "Stir-fry with tuna", "Serve"],
            "time_minutes": 15,
            "difficulty": "easy",
            "nutrition": {"calories": 420, "protein_g": 28, "fat_g": 22, "carbs_g": 24},
        }
