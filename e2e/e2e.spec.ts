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

  // トップページにある「今日の食材から〜」という見出しが表示されるまで待つ
  await expect(
    page.locator('h2:has-text("今日の食材からレシピを提案します")')
  ).toBeVisible();

  // トップページにリダイレクトされるのを待つ
  await expect(page).toHaveURL("/");
  await expect(page.locator("h2")).toHaveText(
    /今日の食材からレシピを提案します/
  );
});

test("レシピを正常に生成できる", async ({ page }) => {
  // すでにログイン済みでトップページにいる状態からテストが始まる

  await expect(page.locator('input[id="ingredient-input"]')).toBeVisible();
  // 食材を入力
  await page.click('input[id="ingredient-input"]');
  await page.keyboard.type("卵");
  await page.keyboard.press("Enter");
  await page.keyboard.type("トマト");
  await page.keyboard.press("Enter");

  // レシピ生成ボタンをクリック
  await page.click('button:has-text("この食材でつくれるレシピをみる")');

  // "RecipeCard"コンポーネントが表示されるのを待つ
  const recipeCard = page.locator(".overflow-hidden.rounded-xl.bg-white");
  await expect(recipeCard).toBeVisible({ timeout: 20000 }); // AIの応答を待つためタイムアウトを20秒に延長

  // RecipeCardの中にh3タグ（タイトル）が存在することを確認
  const title = recipeCard.locator("h3");
  await expect(title).toBeVisible();
});
