<script setup lang="ts">
import type { Recipe } from "~/types/recipe";

defineProps<{
  recipe: Recipe;
}>();

defineEmits(["save"]);
</script>

<template>
  <div
    class="overflow-hidden rounded-xl border border-gray-200 bg-white shadow-lg"
  >
    <div class="p-6 md:p-8">
      <div class="flex flex-col sm:flex-row sm:items-start sm:justify-between">
        <div>
          <h3
            class="text-2xl font-bold tracking-tight text-gray-900 sm:text-3xl"
          >
            {{ recipe.title }}
          </h3>
          <div class="mt-3 flex items-center gap-x-4 text-sm text-gray-500">
            <div class="flex items-center gap-x-1">
              <svg
                xmlns="http://www.w3.org/2000/svg"
                fill="none"
                viewBox="0 0 24 24"
                stroke-width="1.5"
                stroke="currentColor"
                class="h-5 w-5"
              >
                <path
                  stroke-linecap="round"
                  stroke-linejoin="round"
                  d="M12 6v6h4.5m4.5 0a9 9 0 11-18 0 9 9 0 0118 0z"
                />
              </svg>
              <span>約 {{ recipe.time_minutes }}分</span>
            </div>
            <div class="flex items-center gap-x-1">
              <svg
                xmlns="http://www.w3.org/2000/svg"
                fill="none"
                viewBox="0 0 24 24"
                stroke-width="1.5"
                stroke="currentColor"
                class="h-5 w-5"
              >
                <path
                  stroke-linecap="round"
                  stroke-linejoin="round"
                  d="M11.48 3.499a.562.562 0 011.04 0l2.125 5.111a.563.563 0 00.475.345l5.518.442c.499.04.701.663.321.988l-4.204 3.602a.563.563 0 00-.182.557l1.285 5.385a.562.562 0 01-.84.61l-4.725-2.885a.563.563 0 00-.586 0L6.982 20.54a.562.562 0 01-.84-.61l1.285-5.386a.562.562 0 00-.182-.557l-4.204-3.602a.563.563 0 01.321-.988l5.518-.442a.563.563 0 00.475-.345L11.48 3.5z"
                />
              </svg>
              <span>{{ recipe.difficulty }}</span>
            </div>
          </div>
        </div>
        <button
          @click="$emit('save', recipe)"
          class="mt-4 sm:mt-0 sm:ml-6 flex-shrink-0 rounded-lg bg-orange-500 px-5 py-2.5 text-sm font-semibold text-white shadow-sm transition-transform hover:scale-105 hover:bg-orange-600 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-orange-600"
        >
          お気に入りに保存
        </button>
      </div>

      <hr class="my-6 border-gray-200" />

      <div class="grid grid-cols-1 gap-x-8 gap-y-8 md:grid-cols-3">
        <div class="md:col-span-1">
          <h4 class="text-lg font-semibold text-gray-800">材料</h4>
          <ul class="mt-4 space-y-2 text-gray-600">
            <li
              v-for="(item, index) in recipe.ingredients"
              :key="index"
              class="flex justify-between"
            >
              <span>{{ item.name }}</span>
              <span class="font-medium text-gray-800"
                >{{ item.amount }}{{ item.unit }}</span
              >
            </li>
          </ul>
        </div>
        <div class="md:col-span-2">
          <h4 class="text-lg font-semibold text-gray-800">作り方</h4>
          <ol
            class="mt-4 space-y-3 text-gray-700 list-decimal list-outside ml-5"
          >
            <li v-for="(step, index) in recipe.steps" :key="index" class="pl-2">
              {{ step }}
            </li>
          </ol>
        </div>
      </div>

      <div class="mt-8 border-t border-gray-200 pt-6">
        <h4 class="text-base font-semibold text-gray-800">
          栄養情報（1人分目安）
        </h4>
        <dl class="mt-4 grid grid-cols-2 gap-x-6 gap-y-4 sm:grid-cols-4">
          <div class="rounded-lg bg-gray-50 p-3 text-center">
            <dt class="text-sm text-gray-500">カロリー</dt>
            <dd class="font-semibold text-gray-900">
              {{ recipe.nutrition.calories }} kcal
            </dd>
          </div>
          <div class="rounded-lg bg-gray-50 p-3 text-center">
            <dt class="text-sm text-gray-500">たんぱく質</dt>
            <dd class="font-semibold text-gray-900">
              {{ recipe.nutrition.protein_g }} g
            </dd>
          </div>
          <div class="rounded-lg bg-gray-50 p-3 text-center">
            <dt class="text-sm text-gray-500">脂質</dt>
            <dd class="font-semibold text-gray-900">
              {{ recipe.nutrition.fat_g }} g
            </dd>
          </div>
          <div class="rounded-lg bg-gray-50 p-3 text-center">
            <dt class="text-sm text-gray-500">炭水化物</dt>
            <dd class="font-semibold text-gray-900">
              {{ recipe.nutrition.carbs_g }} g
            </dd>
          </div>
        </dl>
      </div>
    </div>
  </div>
</template>
