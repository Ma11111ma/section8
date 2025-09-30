### 2. `github_rules.md`

このファイルは、今後の開発で守るべき GitHub のルールをまとめたものです。全員がこのルールに従うことで、リポジトリを綺麗に保ち、スムーズな開発を実現します。

# GitHub 利用ルール

このリポジトリで開発を進める上での GitHub の利用ルールを定めます。全員がこのルールに従い、円滑なチーム開発を目指しましょう。

## 1. 基本原則 🌟

| No. | 原則                               | 詳細                                                                                   |
| --- | ---------------------------------- | -------------------------------------------------------------------------------------- |
| 1   | `main`ブランチには直接 push しない | 作業は命名規則に従ったブランチを作成して行い、プルリクを通じて `main` にマージする     |
| 2   | 作業前には必ず `pull` する         | 新しいブランチ作成前や作業再開前に `git checkout main` → `git pull origin main` を実行 |
| 3   | こまめに `commit` & `push` する    | 作業の区切りごとにコミットし、1 日の終わりにはプッシュしてローカルとリモートの差を防ぐ |

## 2. ブランチ命名規則 🌿

ブランチ名は `[種別]/[概要]` の形式で、全て英小文字で作成します。
| 種別 | 説明 | 命名形式 | 例 |
|----------|--------------------------------------------|-----------------------------------|-----------------------------|
| feature | 新機能の実装 | feature/[担当者名]/[issue 番号]-[機能名] | feature/name/5-user-login-ui |
| fix | バグ修正 | fix/[担当者名]/[issue 番号]-[修正内容] | fix/name/12-submit-button-bug |
| chore | コード以外の修正（ドキュメント、設定など） | chore/[担当者名]/[タスク名] | chore/name/update-readme |

## 3. コミットメッセージのルール ✍️

コミットメッセージは、後から履歴を見返したときに「何をしたか」が明確にわかるように記述します。
形式: `[type]([scope]): [subject]`

- **type**: コミットの種類

| type     | 説明                                              |
| -------- | ------------------------------------------------- |
| feat     | 新機能の追加                                      |
| fix      | バグ修正                                          |
| docs     | ドキュメントの変更                                |
| style    | コードのフォーマット変更（機能に影響しないもの）  |
| refactor | リファクタリング                                  |
| test     | テストコードの追加・修正                          |
| chore    | 上記以外の雑多な修正（ビルドファイルなど）        |
| scope    | (任意) コミットが影響する範囲 (例: auth, ui, api) |
| subject  | 変更内容の簡潔な説明（50 字以内推奨）             |

**良いコミットメッセージの例**:

```bash
feat(auth): add user registration endpoint
fix(ui): correct typo on login button
docs: update architecture diagram
```

## 4. プルリクエスト (PR) のルール 📬

- **タイトル**: `[type]([scope]): [subject]` の形式で、コミットメッセージと同様に分かりやすく記述します。
- **担当者 (Assignees)**: PR を作成した本人をアサインします。
- **レビュー担当者 (Reviewers)**: 自分以外（今回はもう一方のメンバー）を必ず指定します。
- **説明 (Description)**: 以下のテンプレートを参考に、何をしたのか、なぜしたのかを記述します。

  ```markdown
  ## 概要

  (この PR でやったことを簡潔に)

  ## 変更内容

  (どのファイルをどう修正したか)

  ## 動作確認方法

  (レビュワーがローカルで動作確認できる手順を記載)

  ## 備考

  (特記事項があれば)
  ```

### 4-2. description 作成例

```markdown
## 概要

ユーザーログイン画面を実装しました。

## 変更内容

- `pages/login.vue` を新規作成
- バリデーションロジックを追加
- エラーメッセージの UI を調整

## 動作確認方法

1. `git fetch && git checkout feature/name/5-user-login-ui`
2. `pnpm dev:frontend` を実行
3. ブラウザで `http://localhost:3000/login` を開く
4. 未入力で「ログイン」を押すとエラーメッセージが出ることを確認

## 備考

UI は仮デザイン。正式デザインは Figma に従って別 PR で対応予定。
```

### 4-3. レビュワーの動作確認方法 🔍

レビュワーは、マージ前に PR のブランチをローカルでチェックアウトして動作確認できます。

```bash
# 最新情報を取得
git fetch origin

# PR のブランチをチェックアウト (例: feature/name/5-user-login-ui)
git checkout feature/name/5-user-login-ui

# 必要に応じて依存環境を起動
docker-compose up -d    # データベースなど
pnpm dev:backend        # バックエンド
pnpm dev:frontend       # フロントエンド
```

### 4-4.Merge(マージ)のルール

- 原則として、**自分で作成した PR は自分でマージしません**。
- レビュー担当者が承認 (Approve) した後、レビュー担当者がマージを実行します。
- マージ後は、不要になったブランチを削除 (`Delete branch`) します。
- マージされたら、次の作業に入る前に main ブランチを最新化（`git switch main`, `git pull origin main` ）します。
- main ブランチが最新化されたら、必ず作業ブランチを切って移動（`git switch -c [ブランチ名/命名規則参照してください]`）してから作業をはじめます

## 5. 基本的な環境起動・停止コマンドまとめ

以下に、どのディレクトリで実行するかも含めた、各サーバーの起動・停止コマンドをまとめました。

### 実行場所:

全てのコマンドは、プロジェクトのルートディレクトリ (ai-recipe-app) で実行します。

| サービス          | 起動コマンド                                                                                                                       | 停止方法              | 確認方法                                                                   |
| ----------------- | ---------------------------------------------------------------------------------------------------------------------------------- | --------------------- | -------------------------------------------------------------------------- |
| DB (Docker)       | `docker-compose up -d`                                                                                                             | `docker-compose down` | volumes にデータ保持                                                       |
| Backend (FastAPI) | `pnpm dev:backend` <br>or <br>`source packages/backend/venv/bin/activate && python3 -m uvicorn packages.backend.main:app --reload` | `Ctrl + C`            | `http://127.0.0.1:8000` にアクセスして `{"Hello": "Backend"}` が表示される |
| Frontend (Nuxt)   | `pnpm dev:frontend`                                                                                                                | `Ctrl + C`            | `http://localhost:3000` にアクセス                                         |

<details>

### データベース (Docker) 🐘

起動コマンド:

```Bash
docker-compose up -d
```

(-d はバックグラウンドで起動するオプションです)

停止コマンド:

```Bash
docker-compose down
```

(コンテナを停止し、削除します。データは volumes で保持されます)

### バックエンド (FastAPI) 🚀

起動コマンド: (ターミナルを 1 つ開く)

```Bash
# scriptにまとめた場合下２つのコマンドを以下のひとつのコマンドで実行できる
pnpm dev:backend

# 仮想環境を有効化→このコマンドを実行すると、ターミナルのcdの前に(venv)が表示される
source packages/backend/venv/bin/activate

# FastAPI サーバーを起動
python3 -m uvicorn packages.backend.main:app --reload


```

(ブラウザで http://127.0.0.1:8000 にアクセスして {"Hello": "Backend"} が表示されれば成功)

停止コマンド:
起動したターミナルで `Ctrl + C` を押します。

### フロントエンド (Nuxt) 🌐

起動コマンド: (別の新しいターミナルを開く)

```Bash
pnpm dev:frontend
```

停止コマンド:
起動したターミナルで `Ctrl + C` を押します。

</details>

## チーム開発で使う主なコマンド

## Git コマンド使い分け早見表: `switch`, `restore`, `checkout`

Git バージョン 2.23 以降、ブランチ操作とファイルの復元操作は、役割が明確な`switch`と`restore`コマンドの使用が推奨されています。

| やりたいこと (Goal)              | 具体的な状況 (Situation)                                                                 | 新しいコマンド (推奨)             | 古いコマンド (参考)             |
| :------------------------------- | :--------------------------------------------------------------------------------------- | :-------------------------------- | :------------------------------ |
| **ブランチを切り替えたい**       | 既存の`develop`ブランチに移りたい                                                        | `git switch develop`              | `git checkout develop`          |
| **新しいブランチを作りたい**     | `main`から`feature/login`という名前で新しいブランチを作成し、すぐに作業を開始したい      | `git switch -c feature/login`     | `git checkout -b feature/login` |
| **作業中の変更を取り消したい**   | `main.py`を編集したが、その変更を全て破棄して、最後にコミットした時点の状態に戻したい    | `git restore main.py`             | `git checkout -- main.py`       |
| **`git add`を取り消したい**      | 間違えて`secret.txt`を`git add`してしまったので、ステージング状態から取り下げたい        | `git restore --staged secret.txt` | `git reset HEAD secret.txt`     |
| **過去のコミットの状態を見たい** | `HEAD~3`（3 つ前のコミット）の時点のコードを一時的に確認したい（ブランチは切り替えない） | (この用途は`checkout`が適任)      | `git checkout HEAD~3`           |

### 使い分けのポイント

- **ブランチを移動・作成するとき**: 迷わず`git switch`を使いましょう。安全で意図が明確です。
