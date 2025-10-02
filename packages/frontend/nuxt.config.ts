// packages/frontend/nuxt.config.ts
// // https://nuxt.com/docs/api/configuration/nuxt-config
export default defineNuxtConfig({
  compatibilityDate: "2025-07-15",
  devtools: { enabled: true },

  modules: ["@pinia/nuxt", "@nuxtjs/tailwindcss"],

  // ★ 追加：APIのベースURLを公開設定に
  runtimeConfig: {
    public: {
  // .env で上書き可。なければローカルFastAPIに向く
     apiBase: process.env.NUXT_PUBLIC_API_BASE ?? "http://127.0.0.1:8000",
    },
  },
});