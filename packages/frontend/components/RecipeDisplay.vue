<script setup lang="ts">
type Ingredient = {
  name: string
  amount?: number | string
  unit?: string
}

type Nutrition = {
  calories?: number
  protein_g?: number
  fat_g?: number
  carbs_g?: number
}

type Recipe = {
  title: string
  ingredients: Ingredient[]
  steps: string[]
  time_minutes?: number
  difficulty?: string
  nutrition?: Nutrition
}

const props = defineProps<{
  recipe: Recipe
}>()

// 親に「保存して」と伝えるイベント
const emit = defineEmits<{
  (e: 'save', recipe: Recipe): void
}>()

// 保存中のボタン状態管理（ローディング表示用）
const isSaving = ref(false)

async function onSave() {
  try {
    isSaving.value = true
    // いまは親へ通知するだけ（後続タスクでAPI呼び出しに差し替え）
    emit('save', props.recipe)
  } finally {
    isSaving.value = false
  }
}

</script>

<template>
  <article class="bg-white border rounded-2xl p-6 shadow-sm space-y-6">
    <!-- タイトル -->
    <header class="flex items-center justify-between">
      <div>
       <h2 class="text-2xl font-bold">{{ props.recipe.title }}</h2>
       <p v-if="props.recipe.time_minutes || props.recipe.difficulty" class="text-sm text-gray-500 mt-1">
        <span v-if="props.recipe.time_minutes">所要時間: {{ props.recipe.time_minutes }}分</span>
        <span v-if="props.recipe.time_minutes && props.recipe.difficulty"> / </span>
        <span v-if="props.recipe.difficulty">難易度: {{ props.recipe.difficulty }}</span>
       </p>
      </div>

      <button
        type="button"
        class="px-3 py-2 rounded bg-blue-600 text-white hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed"
        :disabled="isSaving"
        @click="onSave"
        aria-label="このレシピを保存する"
      >
        {{ isSaving ? '保存中…' : 'このレシピを保存する' }}
      </button>
    </header>
    <!-- 材料 -->
    <section>
      <h3 class="text-lg font-semibold mb-2">材料</h3>
      <!-- 読みやすく：先頭ドットを外に出す・行間を少し広げる -->
      <ul class="list-disc pl-6 space-y-1 leading-relaxed">
        <li v-for="(ing, i) in props.recipe.ingredients" :key="i">
          {{ ing.name }}
          <template v-if="ing.amount !== undefined || ing.unit">
           ：{{ ing.amount ?? '' }}{{ ing.unit ?? '' }}
          </template>
        </li>
      </ul>
    </section>

    <!-- 作り方 -->
    <section>
      <h3 class="text-lg font-semibold mb-2">作り方</h3>
      <!-- 改行を反映：whitespace-pre-wrap を li に付与 -->
      <!-- 読みやすく：番号インデント・行間・余白 -->
      <ol class="list-decimal pl-6 space-y-2 leading-relaxed">
        <li
         v-for="(step, i) in props.recipe.steps"
         :key="i"
         class="whitespace-pre-wrap"
        >
         {{ step }}
        </li>
      </ol>
    </section>


    <!-- 栄養情報（あれば） -->
    <section v-if="props.recipe.nutrition" class="text-sm text-gray-700">
      <h3 class="text-lg font-semibold mb-2">栄養情報（1人分目安）</h3>
      <ul class="grid grid-cols-2 gap-x-6 gap-y-1">
        <li v-if="props.recipe.nutrition?.calories">カロリー: {{ props.recipe.nutrition?.calories }} kcal</li>
        <li v-if="props.recipe.nutrition?.protein_g">たんぱく質: {{ props.recipe.nutrition?.protein_g }} g</li>
        <li v-if="props.recipe.nutrition?.fat_g">脂質: {{ props.recipe.nutrition?.fat_g }} g</li>
        <li v-if="props.recipe.nutrition?.carbs_g">炭水化物: {{ props.recipe.nutrition?.carbs_g }} g</li>
      </ul>
    </section>
  </article>
</template>
