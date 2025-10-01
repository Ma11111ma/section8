<template>
  <div class="min-h-screen bg-gray-100 flex items-center justify-center">
    <div class="max-w-md w-full bg-white rounded-lg shadow-md p-8">
      <h2 class="text-2xl font-bold text-center text-gray-800 mb-8">
        新規登録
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
            class="bg-blue-500 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded focus:outline-none focus:shadow-outline w-full"
          >
            登録する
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

// フォームが送信されたときの処理（API連携）
const handleSubmit = async () => {
  console.log("登録API呼び出し");
  console.log("Email:", email.value);
  console.log("Password:", password.value);
  try {
    const response = await $fetch("http://localhost:8000/users/register", {
      method: "POST",
      body: {
        email: email.value,
        password: password.value,
      },
    });
    console.log("登録成功！:", response);
    alert("ユーザー登録が成功しました！");
  } catch (error) {
    console.error("登録失敗：", error);
    alert(
      "ユーザー登録に失敗しました。メールアドレスが既に使用されている可能性があります。"
    );
  }
};
</script>
