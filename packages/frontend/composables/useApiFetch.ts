import { useAuthStore } from "~/stores/auth";
import type { FetchOptions } from "ofetch";
import type { HTTPMethod } from "h3"; // --- ← HTTPメソッド用の型をh3から直接インポート ---

export const useApiFetch = <T>(request: string, options: FetchOptions = {}) => {
  const authStore = useAuthStore();
  const baseURL = "http://localhost:8000";

  const customOptions: FetchOptions = {
    ...options,
    headers: {
      ...options.headers,
    },
  };

  console.log(`[useApiFetch] Requesting: ${request}`);
  console.log(`[useApiFetch] Is logged in? -> ${authStore.isLoggedIn}`);

  // ログインしている場合、Authorizationヘッダーを追加
  if (authStore.isLoggedIn) {
    console.log(
      `[useApiFetch] Attaching token: Bearer ${authStore.token?.substring(
        0,
        15
      )}...`
    );
    customOptions.headers = {
      ...customOptions.headers,
      Authorization: `Bearer ${authStore.token}`,
    };
  }

  return $fetch<T>(request, {
    ...customOptions,
    baseURL,
    // methodの型を明示的に指定
    method: customOptions.method as HTTPMethod,
  });
};
