# DB 設計

ER 図に基づき、各テーブルの詳細を定義します。

### `users` テーブル

ユーザー情報を格納します。

| カラム名          | データ型     | 制約                    | 説明                       |
| :---------------- | :----------- | :---------------------- | :------------------------- |
| `id`              | SERIAL       | PRIMARY KEY             | 主キー (自動採番)          |
| `email`           | VARCHAR(255) | NOT NULL, UNIQUE        | ユーザーのメールアドレス   |
| `hashed_password` | VARCHAR(255) | NOT NULL                | ハッシュ化されたパスワード |
| `created_at`      | TIMESTAMP    | NOT NULL, DEFAULT now() | 登録日時                   |

### `recipes` テーブル

ユーザーが保存したレシピ情報を格納します。

| カラム名       | データ型     | 制約                             | 説明                                  |
| :------------- | :----------- | :------------------------------- | :------------------------------------ |
| `id`           | SERIAL       | PRIMARY KEY                      | 主キー (自動採番)                     |
| `user_id`      | INTEGER      | NOT NULL, FOREIGN KEY (users.id) | どのユーザーのレシピかを示す外部キー  |
| `title`        | VARCHAR(255) | NOT NULL                         | レシピのタイトル                      |
| `ingredients`  | TEXT         | NOT NULL                         | 材料 (改行区切りや JSON 文字列で保存) |
| `instructions` | TEXT         | NOT NULL                         | 作り方の手順                          |
| `created_at`   | TIMESTAMP    | NOT NULL, DEFAULT now()          | 保存日時                              |
