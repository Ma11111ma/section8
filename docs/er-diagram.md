#### `er-diagram.md`

# ER 図

データベースには、ユーザー情報を管理する`users`テーブルと、保存されたレシピを管理する`recipes`テーブルを用意します。

```mermaid
erDiagram
    users {
        int id PK "auto-increment"
        varchar email UK "ユニーク"
        varchar hashed_password
        timestamp created_at
    }

    recipes {
        int id PK "auto-increment"
        int user_id FK "users.id"
        varchar title
        text ingredients "JSON形式の文字列も可"
        text instructions
        timestamp created_at
    }

    users ||--o{ recipes : "has"
```
