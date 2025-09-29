# シーケンス図

主要な機能の処理フローを可視化します。

### 1. ユーザー新規登録

```mermaid
sequenceDiagram
    participant User as 👤 ユーザー
    participant FE as 🌐 Nuxt.js
    participant BE as 🚀 FastAPI
    participant DB as 🐘 DB

    User->>FE: メールアドレスとパスワードを入力し登録ボタンを押す
    FE->>BE: POST /register (email, password)
    BE->>BE: パスワードをハッシュ化
    BE->>DB: INSERT INTO users (email, hashed_password)
    DB-->>BE: 登録成功
    BE-->>FE: 201 Created (登録完了メッセージ)
    FE->>User: 登録完了画面を表示
```

### 2. ログインとレシピ提案

```mermaid
sequenceDiagram
    participant User as 👤 ユーザー
    participant FE as 🌐 Nuxt.js
    participant BE as 🚀 FastAPI
    participant DB as 🐘 DB
    participant AI as 🤖 AI API

    User->>FE: ログイン & 食材入力
    FE->>BE: POST /login (email, password)
    BE->>DB: SELECT hashed_password FROM users WHERE email = ?
    DB-->>BE: ハッシュ化パスワード
    BE->>BE: パスワードを比較検証
    BE-->>FE: 200 OK (JWTトークン)
    FE->>FE: JWTを保存
    FE->>BE: POST /generate-recipe (ingredients) <br> [Header: Authorization: Bearer JWT]
    BE->>BE: JWTを検証
    BE->>AI: レシピ生成をリクエスト (食材情報)
    AI-->>BE: 生成されたレシピ
    BE-->>FE: 200 OK (レシピデータ)
    FE->>User: レシピを表示
```
