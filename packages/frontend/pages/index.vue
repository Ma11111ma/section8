<template>
  <div
    class="min-h-screen bg-gray-100 flex flex-col items-center justify-center"
  >
    <h1 class="text-4xl font-bold mb-4">AIレシピ提案アプリへようこそ！</h1>
    <p class="text-lg text-gray-600">まずはユーザー登録をお願いします。</p>
    <NuxtLink
      to="/register"
      class="mt-8 bg-blue-500 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded"
    >
      新規登録ページへ
    </NuxtLink>
    <NuxtLink
      to="/login"
      class="mt-4 text-sm text-gray-600 hover:text-gray-800"
    >
      すでにアカウントをお持ちの場合はこちら
    </NuxtLink>
  </div>
</template>

<script setup lang="ts">
// トップページには特にロジックは不要なため、script部分は空
</script>
