// packages/frontend/types/recipe.d.ts

// サーバー側の services/recipe_service.py のスキーマと一致させます
export interface Ingredient {
  name: string;
  amount: string;
  unit: string;
}

export interface Nutrition {
  calories: number;
  protein_g: number;
  fat_g: number;
  carbs_g: number;
}

export interface Recipe {
  title: string;
  ingredients: Ingredient[];
  steps: string[];
  time_minutes: number;
  difficulty: "easy" | "medium" | "hard";
  nutrition: Nutrition;
}

export type Ingredient = {
  name: string;
  amount?: number | string;
  unit?: string;
};

export type Nutrition = {
  calories?: number;
  protein_g?: number;
  fat_g?: number;
  carbs_g?: number;
};

export type Recipe = {
  title: string;
  ingredients: Ingredient[];
  steps: string[];
  time_minutes?: number;
  difficulty?: string;
  nutrition?: Nutrition;
};
