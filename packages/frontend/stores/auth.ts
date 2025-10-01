import { defineStore } from "pinia";
import { ref, watch } from "vue";

export const useAuthStore = defineStore("auth", () => {
  // 1. 初期値としてlocalStorageからトークンを読み込む
  const token = ref<string | null>(
    typeof window !== "undefined" ? localStorage.getItem("auth_token") : null
  );

  // 2. tokenの値が変更されたら、自動的にlocalStorageに保存する
  watch(
    token,
    (newToken) => {
      if (newToken) {
        localStorage.setItem("auth_token", newToken);
        console.log("トークンをlocalStorageに保存しました。");
      } else {
        localStorage.removeItem("auth_token");
        console.log("トークンをlocalStorageから削除しました。");
      }
    },
    { immediate: false } // 初期読み込み時の重複書き込みを防ぐ
  );

  // getters
  const isLoggedIn = computed(() => !!token.value);

  // actions
  function setToken(newToken: string) {
    token.value = newToken;
  }

  function logout() {
    token.value = null;
  }

  return {
    token,
    isLoggedIn,
    setToken,
    logout,
  };
});
