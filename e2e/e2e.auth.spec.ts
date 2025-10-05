import { test, expect } from "@playwright/test";

//認証に関するテストをグループ化
test.describe("認証フロー", () => {
  test("正常なユーザーはログインできる", async ({ page }) => {
    await page.goto("/login");
    await page.fill("input[id=email]", "user4@example.com");
    await page.fill("input[id=password]", "pass444");
    await page.click('button:has-text("ログインする")');

    //トップページに遷移して、特定のテキストが表示されるのを確認
    await expect(page.locator("h2")).toHaveText(
      "今日の食材からレシピを提案します"
    );
    await expect(page).toHaveURL("/");
  });

  test("不正なパスワードではログインできない", async ({ page }) => {
    await page.goto("/login");
    await page.fill("input[id=email]", "user4@example.com");
    await page.fill("input[id=password]", "wrong-password");
    await page.click('button:has-text("ログインする")');

    // ログインページに留まり、エラーアラートが表示されることを確認
    // ※今回はalertで実装しているので、dialogイベントをリッスンする
    page.on("dialog", async (dialog) => {
      expect(dialog.message()).toContain("ログインに失敗しました");
      await dialog.dismiss();
    });

    await page.click('button:has-text("ログインする")');

    await expect(page).toHaveURL("/login");
  });

  test("ログイン後、ログアウトできる", async ({ page }) => {
    await page.goto("login");
    await page.fill("input[id=email]", "user4@example.com");
    await page.fill("input[id=password]", "pass444");
    await page.click('button:has-text("ログインする)');

    //トップページに遷移して、特定のテキストが表示されるのを確認
    await expect(page.locator("h2")).toHaveText(
      "今日の食材からレシピを提案します"
    );
    await expect(page).toHaveURL("/");

    // ヘッダーのログアウトボタンをクリック
    await page.click('button:has-Text("ログアウト)');

    //ログインページにリダイレクト
    await expect(page).toHaveURL("/login");
  });
});
