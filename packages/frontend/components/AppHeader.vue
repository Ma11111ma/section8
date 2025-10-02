<template>
  <header class="bg-white shadow-sm">
    <div class="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
      <div class="flex h-16 justify-between">
        <div class="flex items-center">
          <NuxtLink to="/" class="text-xl font-bold text-gray-800">
            AI Recipe Maker
          </NuxtLink>
        </div>
        <div class="flex items-center space-x-4">
          <template v-if="authStore.isLoggedIn">
            <NuxtLink
              to="/my-recipes"
              class="text-gray-600 hover:text-gray-900"
            >
              お気に入りレシピ
            </NuxtLink>
            <button
              @click="handleLogout"
              class="text-gray-600 hover:text-gray-900"
            >
              ログアウト
            </button>
          </template>
          <template v-else>
            <NuxtLink to="/login" class="text-gray-600 hover:text-gray-900">
              ログイン
            </NuxtLink>
            <NuxtLink
              to="/register"
              class="rounded-md bg-green-600 px-4 py-2 text-sm font-semibold text-white shadow-sm hover:bg-green-500"
            >
              新規登録
            </NuxtLink>
          </template>
        </div>
      </div>
    </div>
  </header>
</template>

<script setup lang="ts">
import { useAuthStore } from "~/stores/auth";
const authStore = useAuthStore();
const router = useRouter();

const handleLogout = () => {
  authStore.logout();
  alert("ログアウトしました。");
  router.push("/login");
};
</script>
