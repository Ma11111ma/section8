<!-- packages/frontend/pages/index.vue -->
<script setup lang="ts">
/* ===== 型 ===== */
type Ingredient = { name: string; amount: number; unit: string }
type Nutrition  = { calories: number; protein_g: number; fat_g: number; carbs_g: number }
type Recipe = {
  title: string
  ingredients: Ingredient[]
  steps: string[]
  time_minutes: number
  difficulty: string
  nutrition: Nutrition
}
type GenerateResponse = { provider: string; recipe: Recipe }

/* ===== 状態 ===== */
const ingredientsText = useState<string>('ingredientsText', () => '')
const isLoading       = useState<boolean>('isLoading', () => false)
const recipe          = useState<Recipe | null>('recipe', () => null)
const errorMsg        = useState<string | null>('errorMsg', () => null)

/* ===== 設定（nuxt.config.ts -> runtimeConfig.public.apiBase）===== */
const config = useRuntimeConfig()

/* ===== 生成処理 ===== */
async function generate() {
  errorMsg.value = null
  recipe.value = null
  isLoading.value = true

  try {
    const ingredients = ingredientsText.value
      .split('\n')
      .map(s => s.trim())
      .filter(Boolean)

    // デモ用の人工遅延（任意）
    await new Promise(resolve => setTimeout(resolve, 1500))

    const res = await $fetch<GenerateResponse>('/recipes/generate', {
      baseURL: config.public.apiBase ?? 'http://127.0.0.1:8000',
      method: 'POST',
      body: { ingredients, constraints: {} },
    })
    recipe.value = res.recipe
  } catch (e: any) {
    console.error('APIエラー:', e)
    errorMsg.value = e?.data?.detail ?? e?.message ?? 'レシピの生成に失敗しました。'
  } finally {
    isLoading.value = false
  }
}


function handleSave(r: Recipe) {
  console.log('保存リクエスト:', r.title);
  // TODO: 後続タスクでログイン確認 → 保存API呼び出しに差し替え
}

/* プレースホルダ（複数行）を見やすく保持 */
const placeholder = `卵
トマト
ツナ缶`
</script>

<template>
  <main class="min-h-screen bg-gray-50">
    <div class="mx-auto max-w-2xl p-6 space-y-8">
      <!-- ヘッダー -->
      <header class="space-y-2">
        <h1 class="text-3xl font-bold">AIレシピ提案アプリへようこそ！</h1>
        <p class="text-gray-600">まずは食材を入れてレシピを作ってみましょう。</p>
      </header>

      <!-- 認証ナビ -->
      <nav class="space-x-4">
        <NuxtLink to="/register" class="rounded bg-blue-600 px-4 py-2 text-white hover:bg-blue-700">
          新規登録
        </NuxtLink>
        <NuxtLink to="/login" class="text-blue-700 hover:underline">
          ログインはこちら
        </NuxtLink>
      </nav>

      <!-- 入力フォーム -->
      <section class="space-y-3">
        <label class="block text-sm font-medium text-gray-700">
          食材（1行につき1つ）：
          <span class="text-gray-400">例: 卵↵ トマト↵ ツナ缶</span>
        </label>

        <textarea
          v-model="ingredientsText"
          rows="6"
          :placeholder="placeholder"
          class="w-full rounded border p-3 focus:outline-none focus:ring-2 focus:ring-black"
        />

        <button
          :disabled="isLoading || !ingredientsText.trim()"
          @click="generate"
          :aria-busy="isLoading"
          class="rounded bg-black px-4 py-2 text-white disabled:cursor-not-allowed disabled:opacity-50"
        >
          {{ isLoading ? '生成中…' : 'レシピを生成' }}
        </button>

        <p v-if="errorMsg" class="text-red-600">{{ errorMsg }}</p>
      </section>

      <!-- 結果表示 -->
      <section v-if="recipe" class="space-y-4">
        <h2 class="font-semibold">生成結果</h2>
        <!-- components/RecipeDisplay.vue を自動インポート -->
        <RecipeDisplay :recipe="recipe" @save="handleSave" />
        <!-- デバッグ用
        <pre class="whitespace-pre-wrap text-sm overflow-x-auto">{{ recipe }}</pre>
        -->
      </section>
    </div>
  </main>
</template>
