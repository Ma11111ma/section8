<template>
  <div class="min-h-screen bg-gray-100 flex items-center justify-center">
    <div class="max-w-md w-full bg-white rounded-lg shadow-md p-8">
      <h2 class="text-2xl font-bold text-center text-gray-800 mb-8">
        ログイン
      </h2>
      <form @submit.prevent="handleSubmit">
        <div class="mb-4">
          <label for="email" class="block text-gray-700 text-sm font-bold mb-2"
            >メールアドレス</label
          >
          <input
            id="email"
            v-model="email"
            type="email"
            placeholder="user@example.com"
            class="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:shadow-outline"
            required
          />
        </div>
        <div class="mb-6">
          <label
            for="password"
            class="block text-gray-700 text-sm font-bold mb-2"
            >パスワード</label
          >
          <input
            id="password"
            v-model="password"
            type="password"
            placeholder="******************"
            class="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 mb-3 leading-tight focus:outline-none focus:shadow-outline"
            required
          />
        </div>
        <div class="flex items-center justify-between">
          <button
            type="submit"
            class="bg-green-500 hover:bg-green-700 text-white font-bold py-2 px-4 rounded focus:outline-none focus:shadow-outline w-full"
          >
            ログインする
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from "vue";

// フォームの入力値を保持するためのリアクティブな変数
const email = ref("");
const password = ref("");

// フォームが送信されたときの処理（API連携は後のタスクで実装）
const handleSubmit = async () => {
  console.log("ログインボタンAPI呼び出し");
  console.log("Email:", email.value);
  console.log("Password:", password.value);
  try {
    const response = await $fetch("http://localhost:8000/users/login", {
      method: "POST",
      // x-www-form-urlencoded形式で送信するために`body`をURLSearchParamsでラップ
      body: new URLSearchParams({
        username: email.value,
        password: password.value,
      }),
      headers: {
        "Content-Type": "application/x-www-form-urlencoded",
      },
    });
    console.log("ログイン成功！");
    alert("ログインに成功しました！");
  } catch (error) {
    console.error("ログイン失敗：", error);
    alert(
      "ログインに失敗しました。メールアドレスまたはパスワードを確認してください。"
    );
  }
};
</script>
