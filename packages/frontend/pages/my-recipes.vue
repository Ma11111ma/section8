<template>
  <div class="max-w-4xl mx-auto p-6">
    <h1 class="text-3xl font-bold mb-6">保存したレシピ一覧</h1>

    <div v-if="pending" class="text-center text-gray-500">
      <p>読み込み中...</p>
    </div>

    <div v-else-if="error" class="p-4 bg-red-100 text-red-700 rounded">
      <p>エラーが発生しました: {{ error.message }}</p>
    </div>

    <div
      v-else-if="!recipes || recipes.length === 0"
      class="text-center text-gray-500"
    >
      <p>保存されたレシピはまだありません。</p>
      <NuxtLink to="/" class="text-blue-500 hover:underline"
        >レシピを生成する</NuxtLink
      >
    </div>

    <div v-else class="space-y-4">
      <div
        v-for="recipe in recipes"
        :key="recipe.id"
        class="bg-white p-4 rounded-lg shadow-md flex justify-between items-center"
      >
        <div>
          <h2 class="text-xl font-semibold">{{ recipe.title }}</h2>
          <p class="text-sm text-gray-600">
            作成日: {{ new Date(recipe.created_at).toLocaleDateString() }}
          </p>
        </div>
        <button
          @click="handleDelete(recipe.id)"
          class="bg-red-500 hover:bg-red-700 text-white font-bold py-2 px-4 rounded"
        >
          削除
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, watch } from "vue";
import { useApiFetch } from "~/composables/useApiFetch";
import { useAuthStore } from "~/stores/auth";

const recipes = ref<any[]>([]);
const pending = ref(true);
const error = ref<Error | null>(null);
const authStore = useAuthStore();

const fetchRecipes = async () => {
  pending.value = true;
  error.value = null;
  try {
    const data = await useApiFetch<any[]>("/recipes");
    recipes.value = data;
  } catch (e: any) {
    error.value = e;
  } finally {
    pending.value = false;
  }
};

const handleDelete = async (recipeId: number) => {
  if (!confirm("本当にこのレシピを削除しますか？")) {
    return;
  }
  try {
    await useApiFetch(`/recipes/${recipeId}`, { method: "DELETE" });
    alert("レシピを削除しました。");
    await fetchRecipes();
  } catch (e: any) {
    console.error("削除失敗:", e);
    alert("レシピの削除に失敗しました。");
  }
};

// --- ↓ onMountedからwatchに変更 ---
watch(
  () => authStore.isLoggedIn,
  (isLoggedIn) => {
    if (isLoggedIn) {
      // ログイン状態がtrueになったらレシピを取得する
      fetchRecipes();
    } else {
      // ログアウトした場合などを考慮
      error.value = new Error("このページを表示するにはログインが必要です。");
      pending.value = false;
      recipes.value = [];
    }
  },
  { immediate: true } // ページ読み込み時に即時実行する
);
</script>
