# MVP アプリ設計書 (AI レシピ提案アプリ)

## 1. MVP の目的

「冷蔵庫にある食材から AI がレシピを提案し、気に入ったものを保存・閲覧できる」という、アプリケーションの最も核となる価値をユーザーに提供し、その体験を検証する。

## 2. MVP の主要機能

以下の機能に絞って開発を行う。

1.  **ユーザー認証機能**: 新規登録とログインができる。
2.  **AI レシピ提案機能**: 入力された食材リストに基づき、AI がレシピを 1 つ提案する。
3.  **レシピ保存機能 (Create)**: 提案されたレシピを自分のアカウントに保存できる。
4.  **レシピ一覧表示機能 (Read)**: 保存したレシピの一覧を閲覧できる。

※レシピの更新(Update)と削除(Delete)は MVP 後のアップデートで対応する。

## 3. MVP の画面構成

1.  **トップページ兼ログイン/登録ページ**: 未ログイン時はログイン/登録フォーム、ログイン時はレシピ提案機能を表示する。
2.  **レシピ提案ページ**: 食材入力フォームと、AI からの結果表示エリアを持つ。
3.  **マイページ (保存済みレシピ一覧)**: 自分が保存したレシピが一覧で表示される。

---

## 4. API 設計書 (MVP 版)

### 認証 API

#### `POST /users/register`

- **概要**: 新しいユーザーを作成する。
- **認証**: 不要
- **入力例 (Request Body)**:
  ```json
  {
    "email": "test@example.com",
    "password": "securepassword123"
  }
  ```
- **出力例 (Response Body)**:
  ```json
  {
    "id": 1,
    "email": "test@example.com"
  }
  ```

#### `POST /users/login`

- **概要**: ログインし、認証用の JWT トークンを発行する。
- **認証**: 不要
- **入力例 (Request Body)**:
  ```json
  {
    "email": "test@example.com",
    "password": "securepassword123"
  }
  ```
- **出力例 (Response Body)**:
  ```json
  {
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "token_type": "bearer"
  }
  ```

### レシピ API

#### `POST /recipes/generate`

- **概要**: 食材リストを元に、外部 AI API を利用してレシピを生成する。
- **認証**: `Authorization: Bearer <JWT>`
- **入力例 (Request Body)**:
  ```json
  {
    "ingredients": ["鶏もも肉", "玉ねぎ", "卵", "醤油", "みりん"]
  }
  ```
- **出力例 (Response Body)**:
  ```json
  {
    "title": "絶品！親子丼",
    "ingredients": "鶏もも肉 200g\n玉ねги 1/2個\n卵 2個\n醤油 大さじ2\nみりん 大さじ2",
    "instructions": "1. 鶏もも肉と玉ねぎをスライスします。\n2. フライパンに醤油とみりんを入れ、鶏肉と玉ねぎを煮ます。\n3. 溶き卵を回し入れ、半熟になったら火を止めます。"
  }
  ```

#### `POST /recipes`

- **概要**: 生成されたレシピを自分のアカウントに保存する。
- **認証**: `Authorization: Bearer <JWT>`
- **入力例 (Request Body)**:
  ```json
  {
    "title": "絶品！親子丼",
    "ingredients": "鶏もも肉 200g\n玉ねぎ 1/2個...",
    "instructions": "1. 鶏もも肉と玉ねぎをスライスします..."
  }
  ```
- **出力例 (Response Body)**:
  ```json
  {
    "id": 1,
    "user_id": 1,
    "title": "絶品！親子丼",
    "ingredients": "鶏もも肉 200g\n玉ねぎ 1/2個...",
    "instructions": "1. 鶏もも肉と玉ねぎをスライスします...",
    "created_at": "2025-09-30T10:00:00Z"
  }
  ```

#### `GET /recipes`

- **概要**: 自分が保存したレシピの一覧を取得する。
- **認証**: `Authorization: Bearer <JWT>`
- **入力例**: なし
- **出力例 (Response Body)**:
  ```json
  [
    {
      "id": 1,
      "user_id": 1,
      "title": "絶品！親子丼",
      "ingredients": "...",
      "instructions": "...",
      "created_at": "2025-09-30T10:00:00Z"
    }
  ]
  ```
