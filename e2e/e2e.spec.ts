import { test, expect } from "@playwright/test";

// すべてのテストの前に、毎回ログイン処理を実行する
test.beforeEach(async ({ page }) => {
  // ログインページにアクセス
  await page.goto("/login");

  // ログイン情報を入力
  // 事前にテスト用のユーザーをDBに登録しておく必要があります
  await page.fill('input[id="email"]', "user4@example.com");
  await page.fill('input[id="password"]', "pass444");

  // ログインボタンをクリック
  await page.click('button:has-text("ログインする")');

  // トップページにリダイレクトされるのを待つ
  await expect(page).toHaveURL("/");
  await expect(page.locator("h2")).toHaveText(
    /冷蔵庫にある食材からレシピを提案します/
  );
});

test("レシピを正常に生成できる", async ({ page }) => {
  // すでにログイン済みでトップページにいる状態からテストが始まる

  // 食材を入力
  await page.click('input[id="ingredient-input"]');
  await page.keyboard.type("卵");
  await page.keyboard.press("Enter");
  await page.keyboard.type("トマト");
  await page.keyboard.press("Enter");

  // レシピ生成ボタンをクリック
  await page.click('button:has-text("この食材でつくれるレシピをみる")');

  // 結果が表示されるのを待つ
  await expect(page.locator('h3:has-text("モック・トマトパスタ")')).toBeVisible(
    { timeout: 10000 }
  ); // AIの応答を待つため少し長めに
});
