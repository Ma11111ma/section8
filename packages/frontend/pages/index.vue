<!-- packages/frontend/pages/index.vue -->
<script setup lang="ts">
import type { Recipe } from "~/types/recipe";
import { useAuthStore } from "~/stores/auth";

type GenerateResponse = { provider: string; recipe: Recipe };

const ingredients = ref<string[]>([]); // textから配列に変更
const currentIngredient = ref(""); // 入力中の食材
const isLoading = ref(false);
const recipe = ref<Recipe | null>(null);
const errorMsg = ref<string | null>(null);

/* ===== 設定（nuxt.config.ts -> runtimeConfig.public.apiBase）===== */
const config = useRuntimeConfig();
const authStore = useAuthStore();

// 食材をタグとして追加する関数
const addIngredient = () => {
  const name = currentIngredient.value.trim();
  if (name && !ingredients.value.includes(name)) {
    ingredients.value.push(name);
  }
  currentIngredient.value = "";
};

/* ===== レシピ生成処理 ===== */
async function generate() {
  errorMsg.value = null;
  recipe.value = null;
  isLoading.value = true;

  try {
    const res = await useApiFetch<GenerateResponse>("/recipes/generate", {
      method: "POST",
      body: { ingredients: ingredients.value, constraints: {} },
    });
    recipe.value = res.recipe;
  } catch (e: any) {
    console.error("APIエラー:", e);
    errorMsg.value =
      e?.data?.detail ?? e?.message ?? "レシピの生成に失敗しました。";
  } finally {
    isLoading.value = false;
  }
}

// レシピ保存処理
async function handleSave(r: Recipe) {
  try {
    await useApiFetch("/recipes/", {
      method: "POST",
      body: {
        title: r.title,
        ingredients: r.ingredients.map((i) => `${i.name} ${i.amount}${i.unit}`), // 文字列の配列に変換
        instructions: r.steps.join("\n"), // 1つの文字列に変換
      },
    });
    alert(`「${r.title}」をお気に入りに保存しました！`);
  } catch (e) {
    console.error("保存エラー:", e);
    alert("レシピの保存に失敗しました。");
  }
}
</script>

<template>
  <div>
    <AppHeader />

    <main class="min-h-screen bg-gray-50">
      <div
        class="mx-auto max-w-4xl px-4 py-8 sm:px-6 sm:py-12 lg:px-8 space-y-10"
      >
        <template v-if="authStore.isLoggedIn">
          <section
            class="space-y-4 rounded-xl bg-white p-6 shadow-md transition hover:shadow-lg"
          >
            <h2 class="text-xl font-bold text-gray-800">
              今日の食材からレシピを提案します
            </h2>
            <div>
              <label
                for="ingredient-input"
                class="block text-sm font-medium leading-6 text-gray-900"
              >
                食材を入力してEnterキーを押してください
              </label>
              <div class="mt-2 flex rounded-lg shadow-sm">
                <input
                  id="ingredient-input"
                  v-model="currentIngredient"
                  @keydown.enter.prevent="addIngredient"
                  type="text"
                  placeholder="例: 鶏むね肉"
                  class="block w-full flex-1 rounded-none rounded-l-md border-0 py-2.5 text-gray-900 ring-1 ring-inset ring-gray-300 placeholder:text-gray-400 focus:ring-2 focus:ring-inset focus:ring-orange-500 sm:text-sm"
                />
                <button
                  @click="addIngredient"
                  type="button"
                  class="inline-flex items-center rounded-r-md border border-l-0 border-gray-300 bg-gray-50 px-4 py-2 text-sm font-medium text-gray-700 hover:bg-gray-100"
                >
                  追加
                </button>
              </div>
            </div>

            <div
              v-if="ingredients.length > 0"
              class="flex flex-wrap gap-2 pt-2"
            >
              <span
                v-for="(ing, index) in ingredients"
                :key="index"
                class="inline-flex items-center gap-x-1.5 rounded-full bg-green-100 px-2.5 py-1 text-sm font-medium text-green-800"
              >
                {{ ing }}
                <button
                  @click="ingredients.splice(index, 1)"
                  type="button"
                  class="group relative -mr-1 h-4 w-4 rounded-full hover:bg-green-600/20"
                >
                  <svg
                    viewBox="0 0 14 14"
                    class="h-4 w-4 text-green-700 group-hover:text-green-800"
                  >
                    <path d="M4 4l6 6m0-6l-6 6" />
                  </svg>
                </button>
              </span>
            </div>

            <button
              :disabled="isLoading || ingredients.length === 0"
              @click="generate"
              :aria-busy="isLoading"
              class="flex w-full justify-center rounded-lg bg-orange-500 px-4 py-2.5 text-sm font-semibold text-white shadow-sm transition-transform hover:scale-105 hover:bg-orange-600 disabled:cursor-not-allowed disabled:opacity-50"
            >
              {{
                isLoading ? "レシピを生成中…" : "この食材でつくれるレシピをみる"
              }}
            </button>
          </section>

          <div v-if="isLoading" class="flex justify-center p-12">
            <div
              class="h-10 w-10 animate-spin rounded-full border-4 border-orange-500 border-t-transparent"
            ></div>
          </div>
          <p
            v-if="errorMsg"
            class="rounded-md bg-red-50 p-4 text-sm font-medium text-red-700"
          >
            {{ errorMsg }}
          </p>

          <section v-if="recipe">
            <RecipeCard :recipe="recipe" @save="handleSave" />
          </section>
        </template>

        <template v-else>
          <div class="text-center rounded-xl bg-white p-12 shadow-lg">
            <h2 class="text-3xl font-bold tracking-tight text-gray-900">
              ようこそ！
            </h2>
            <p class="mt-4 text-lg leading-8 text-gray-600">
              家にある食材を入力するだけで、<br />AIがあなたにぴったりのレシピを提案します。
            </p>
            <div class="mt-10 flex items-center justify-center gap-x-6">
              <NuxtLink
                to="/login"
                class="rounded-md bg-orange-500 px-5 py-3 text-base font-semibold text-white shadow-sm transition-transform hover:scale-105 hover:bg-orange-600 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-orange-600"
              >
                ログインして始める
              </NuxtLink>
              <NuxtLink
                to="/register"
                class="text-base font-semibold leading-6 text-gray-900"
                >新規登録はこちら <span aria-hidden="true">→</span></NuxtLink
              >
            </div>
          </div>
        </template>
      </div>
    </main>
  </div>
</template>

<style scoped>
/* SVGアイコン用のストローク設定 */
svg {
  stroke: currentColor;
  stroke-width: 1.5;
  stroke-linecap: round;
  stroke-linejoin: round;
  fill: none;
}
</style>
