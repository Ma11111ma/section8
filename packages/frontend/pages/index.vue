<script setup lang="ts">
const ingredientsText = useState<string>("ingredientsText", () => "");
const loading = ref(false);
const result = ref<any | null>(null);
const errorMsg = ref<string | null>(null);

async function generate() {
  errorMsg.value = null;
  result.value = null;
  loading.value = true;
  try {
    const ingredients = ingredientsText.value
      .split("\n")
      .map((s) => s.trim())
      .filter(Boolean);
      
    // 確認用の人工遅延（1.5秒）
    await new Promise((resolve) => setTimeout(resolve, 1500));

    const res = await $fetch("/generate-recipe", {
      baseURL: "http://127.0.0.1:8000", // FastAPI 側
      method: "POST",
      body: { ingredients, constraints: {} },
    });
    result.value = res;
  } catch (e: any) {
    // サーバのdetailがあれば優先
    console.log("APIエラー：", e);
    errorMsg.value =
      "レシピの生成に失敗しました。サーバーが起動していないか、問題が発生した可能性があります。";
  } finally {
    loading.value = false;
  }
}
</script>

<template>
  <main class="min-h-screen bg-gray-50">
    <div class="max-w-2xl mx-auto p-6 space-y-8">
      <!-- ヘッダー -->
      <header class="space-y-2">
        <h1 class="text-3xl font-bold">AIレシピ提案アプリへようこそ！</h1>
        <p class="text-gray-600">
          まずは食材を入れてレシピを作ってみましょう。
        </p>
      </header>

      <!-- 認証ナビ -->
      <nav class="space-x-4">
        <NuxtLink
          to="/register"
          class="bg-blue-600 hover:bg-blue-700 text-white px-4 py-2 rounded"
        >
          新規登録
        </NuxtLink>
        <NuxtLink to="/login" class="text-blue-700 hover:underline">
          ログインはこちら
        </NuxtLink>
      </nav>

      <!-- 入力フォーム -->
      <section class="space-y-3">
        <label class="block text-sm font-medium text-gray-700">
          食材（1行につき1つ）：<span class="text-gray-400"
            >例: 卵↵ トマト↵ ツナ缶</span
          >
        </label>

        <textarea
          v-model="ingredientsText"
          rows="6"
          placeholder="卵
                      トマト
                      ツナ缶"
          class="w-full border rounded p-3 focus:outline-none focus:ring-2 focus:ring-black"
        />

        <button
          :disabled="loading || !ingredientsText.trim()"
          @click="generate"
          class="px-4 py-2 rounded bg-black text-white disabled:opacity-50 disabled:cursor-not-allowed"
        >
          {{ loading ? "生成中…" : "レシピを生成" }}
        </button>

        <p v-if="errorMsg" class="text-red-600">{{ errorMsg }}</p>
      </section>

      <!-- 結果表示 -->
      <section v-if="result" class="space-y-4">
        <h2 class="font-semibold">生成結果</h2>

        <!-- コンポーネントで見やすく表示 -->
        <RecipeDisplay v-if="result?.recipe" :recipe="result.recipe" />

        <!-- デバッグ用（必要なら残す） -->
        <!-- <pre class="whitespace-pre-wrap text-sm overflow-x-auto">{{ result }}</pre> -->
      </section>
    </div>
  </main>
</template>
