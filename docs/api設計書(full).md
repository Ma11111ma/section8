# API 設計書 (Full Ver.)

このドキュメントは、AI レシピ提案アプリの全ての API エンドポイントの仕様を定義します。

---

## 認証 API (`/users`)

### `POST /users/register`

- **概要**: 新しいユーザーアカウントを作成する。
- **認証**: 不要
- **リクエストボディ**:
  ```json
  {
    "email": "user@example.com",
    "password": "securepassword123"
  }
  ```
- **レスポンス (201 Created)**:
  ```json
  {
    "id": 1,
    "email": "user@example.com"
  }
  ```

### `POST /users/login`

- **概要**: ユーザー認証を行い、JWT アクセストークンを発行する。
- **認証**: 不要
- **リクエストボディ**:
  ```json
  {
    "email": "user@example.com",
    "password": "securepassword123"
  }
  ```
- **レスポンス (200 OK)**:
  ```json
  {
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "token_type": "bearer"
  }
  ```

---

## レシピ API (`/recipes`)

### `POST /recipes/generate`

- **概要**: 提供された食材リストに基づき、外部 AI API を利用してレシピを 1 つ生成する。この時点ではデータベースには保存されない。
- **認証**: `Authorization: Bearer <JWT>`
- **リクエストボディ**:
  ```json
  {
    "ingredients": ["鶏もも肉", "玉ねぎ", "卵"]
  }
  ```
- **レスポンス (200 OK)**:
  ```json
  {
    "title": "絶品！親子丼",
    "ingredients": "鶏もも肉 200g\n玉ねぎ 1/2個\n卵 2個...",
    "instructions": "1. 鶏もも肉と玉ねぎをスライスします..."
  }
  ```

### `POST /recipes`

- **概要**: 新しいレシピを自分のアカウントに保存する (Create)。
- **認証**: `Authorization: Bearer <JWT>`
- **リクエストボディ**:
  ```json
  {
    "title": "絶品！親子丼",
    "ingredients": "鶏もも肉 200g...",
    "instructions": "1. 鶏もも肉と玉ねぎをスライスします..."
  }
  ```
- **レスポンス (201 Created)**:
  ```json
  {
    "id": 1,
    "user_id": 1,
    "title": "絶品！親子丼",
    "ingredients": "鶏もも肉 200g...",
    "instructions": "1. 鶏もも肉と玉ねぎをスライスします...",
    "created_at": "2025-09-30T10:00:00Z"
  }
  ```

### `GET /recipes`

- **概要**: 自分が保存した全てのレシピを取得する (Read all)。
- **認証**: `Authorization: Bearer <JWT>`
- **リクエストボディ**: なし
- **レスポンス (200 OK)**:
  ```json
  [
    {
      "id": 1,
      "user_id": 1,
      "title": "絶品！親子丼",
      "created_at": "2025-09-30T10:00:00Z"
    }
  ]
  ```

### `GET /recipes/{recipe_id}`

- **概要**: ID を指定して、特定の保存済みレシピを 1 件取得する (Read one)。
- **認証**: `Authorization: Bearer <JWT>`
- **リクエストボディ**: なし
- **レスポンス (200 OK)**:
  ```json
  {
    "id": 1,
    "user_id": 1,
    "title": "絶品！親子丼",
    "ingredients": "鶏もも肉 200g...",
    "instructions": "1. 鶏もも肉と玉ねぎをスライスします...",
    "created_at": "2025-09-30T10:00:00Z"
  }
  ```

### `PUT /recipes/{recipe_id}`

- **概要**: ID を指定して、保存済みレシピの内容を更新する (Update)。
- **認証**: `Authorization: Bearer <JWT>`
- **リクエストボディ**:
  ```json
  {
    "title": "究極の親子丼",
    "ingredients": "【更新版】鶏もも肉 250g...",
    "instructions": "【更新版】1. 鶏もも肉と玉ねぎを..."
  }
  ```
- **レスポンス (200 OK)**:
  ```json
  {
    "id": 1,
    "user_id": 1,
    "title": "究極の親子丼",
    "ingredients": "【更新版】鶏もも肉 250g...",
    "instructions": "【更新版】1. 鶏もも肉と玉ねぎを...",
    "created_at": "2025-09-30T10:00:00Z"
  }
  ```

### `DELETE /recipes/{recipe_id}`

- **概要**: ID を指定して、保存済みレシピを削除する (Delete)。
- **認証**: `Authorization: Bearer <JWT>`
- **リクエストボディ**: なし
- **レスポンス (204 No Content)**: ボディなし

---

## 外部 API 連携 (バックエンド内部)

### OpenAI API (`gpt-3.5-turbo` / `gpt-4` 等)

- **エンドポイント**: `https://api.openai.com/v1/chat/completions`
- **メソッド**: `POST`
- **リクエストのポイント**:
  - `system` プロンプトで「あなたはプロの料理家です。レスポンスは必ず指定の JSON 形式で返してください。」と役割と出力形式を厳密に指示する。
  - `response_format: { "type": "json_object" }` を指定し、JSON モードを利用する。

### Google Gemini API (`gemini-pro`)

- **エンドポイント**: `https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent`
- **メソッド**: `POST`
- **リクエストのポイント**:
  - プロンプトの末尾に「レスポンスは必ず指定の JSON 形式の文字列のみで返してください。」と念押しする。
