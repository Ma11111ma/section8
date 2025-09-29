# チーム開発 環境構築 完全手順書

## 概要

このドキュメントは、2 名の開発チームがゼロから完全に同一のローカル開発環境を構築するための、網羅的な手順書です。

---

### 0. 前提条件 (必須ツール)

この開発環境を構築する前に、お使いの PC に以下のツールがインストールされていることを確認してください。

- **Git**: バージョン管理システム
- **Node.js**: `v18` 以上推奨
- **pnpm**: Node.js のパッケージマネージャ (`npm install -g pnpm` でインストール)
- **Python**: `3.10` 以上推奨
- **Docker** および **Docker Compose**: コンテナ実行環境

### 1. 最初の 1 名（代表者）が行う作業

#### 1.1. GitHub リポジトリの準備

1.  GitHub 上で、**空のリポジトリを作成**します。（`README`などの自動生成は行わないでください）
2.  `Settings` > `Collaborators` から、もう 1 人のメンバーを招待します。

#### 1.2. ローカルでのプロジェクト初期化

1.  ローカル PC でプロジェクトを保存したい場所に移動し、フォルダを作成・移動します。
    ```bash
    mkdir ai-recipe-app
    cd ai-recipe-app
    git init
    ```
2.  プロジェクトルートに`.gitignore`ファイルを作成し、以下の内容を貼り付けます。

    ```gitignore
    # OS / Editor
    .DS_Store
    .vscode/

    # Environment variables
    .env

    # Node.js
    node_modules/
    .pnpm-store/

    # Nuxt.js
    .nuxt/
    .output/
    dist/

    # Python
    venv/
    __pycache__/
    *.pyc
    ```

#### 1.3. モノレポの骨格作成

1.  ルートディレクトリで以下のコマンドを実行します。
    ```bash
    pnpm init
    touch pnpm-workspace.yaml
    mkdir -p packages/frontend packages/backend
    ```
2.  `pnpm-workspace.yaml`に以下を記述します。
    ```yaml
    packages:
      - "packages/*"
    ```
3.  便利なスクリプトの追加
    毎回 pnpm --filter frontend dev のような長いコマンドを打つのは少し面倒です。プロジェクトルートの package.json に、各サーバーを起動するためのショートカットコマンド（スクリプト）を定義すると、非常に便利になります。

    **1.3** の pnpm init で生成されたルートの `package.json` に、"scripts"を以下のように追加・編集する。

    ```script

         {
          "name": "ai-recipe-app",
           "private": true,
            "scripts": {
           //ここからの２行が重要！
            "dev:frontend": "pnpm --filter frontend dev",
             "dev:backend": "cd packages/backend && source venv/bin/activate && python3 -m uvicorn main:app --reload"
            },
          "devDependencies": {
         // ...
       }
        }

    ```

#### 1.4. バックエンド (FastAPI) の設定

1.  バックエンド用のファイルを作成します。

        - `packages/backend`内に`main.py`を作成し、以下を記述します。
          ```python
          from fastapi import FastAPI
          app = FastAPI()
          @app.get("/")
          def read_root():
              return {"Hello": "Backend"}
          ```
        - `packages/backend`内に`.env.example`（共有用テンプレート）を作成し、以下を記述します。
          ```
          DATABASE_URL="postgresql://user:password@localhost:5432/recipe_app"
          OPENAI_API_KEY=""
          GEMINI_API_KEY=""
          ```
        - `packages/backend`内に`.env`（自分用の鍵）を作成し、以下を記述・保存します。**このファイルは Git で共有されません。**

          ```
          DATABASE_URL="postgresql://user:password@localhost:5432/recipe_app"
          OPENAI_API_KEY="あなたのOpenAIキー"
          GEMINI_API_KEY="あなたのGeminiキー"
          ```

<details>

## API キーの作成方法

### 1. OpenAI API キー

OpenAI 公式サイトにアクセス:
https://platform.openai.com/ にアクセスし、アカウント登録（Sign up）またはログインします。

API キー管理ページへ移動:
ログイン後、左側のメニューから「API keys」を選択します。

新しいキーを作成:
「Create new secret key」ボタンをクリックします。キーの名前（例: recipe-app-key）を入力し、「Create secret key」をクリックします。

キーをコピーして保存:
sk-で始まる非常に長い文字列が表示されます。このキーは一度しか表示されません。 必ずコピーして、あなたの PC の.env ファイル内の OPENAI_API_KEY="..."の部分に貼り付けてください。

### 2. Google Gemini API キー

Google AI Studio にアクセス:
https://aistudio.google.com/ にアクセスし、お持ちの Google アカウントでログインします。利用規約への同意を求められた場合は、内容を確認して同意します。

API キーを取得:
左上にある「Get API key」ボタンをクリックします。

新しいキーを作成:
表示されたポップアップで「Create API key in new project」をクリックします。

キーをコピーして保存:
AIza...で始まる長い文字列が表示されます。こちらもコピーして、あなたの PC の.env ファイル内の GEMINI_API_KEY="..."の部分に貼り付けてください。

これらの手順で取得したキーを設定することで、あなたのアプリケーションから AI の機能を呼び出せるようになります。

</details>

---

2.  バックエンドの依存関係をインストールし、`requirements.txt`を作成します。
    ```bash
    cd packages/backend
    python3 -m venv venv
    source venv/bin/activate
    pip install fastapi "uvicorn[standard]" python-dotenv openai google-generativeai psycopg2-binary sqlalchemy alembic "python-jose[cryptography]" "passlib[bcrypt]"
    pip freeze > requirements.txt
    deactivate
    cd ../..
    ```

#### 1.5. フロントエンド (Nuxt.js) の設定

1.  Nuxt プロジェクトのファイルを作成します。

    ```bash
    pnpm dlx nuxi@latest init packages/frontend --install=false
    ```

    - `Initialize git repository?` と聞かれたら **No** を選択してください。

#### 1.6. データベース (Docker) の設定

1.  プロジェクトのルートに`docker-compose.yml`を作成し、以下を記述します。
    ```yaml
    version: "3.8"
    services:
      db:
        image: postgres:15
        container_name: recipe_app_db
        ports:
          - "5432:5432"
        environment:
          - POSTGRES_USER=user
          - POSTGRES_PASSWORD=password
          - POSTGRES_DB=recipe_app
        volumes:
          - postgres_data:/var/lib/postgresql/data
    volumes:
      postgres_data:
    ```

#### 1.7. GitHub への初回プッシュ

1.  ここまでの全ての変更をコミットし、GitHub にプッシュします。
    ```bash
    git add .
    git commit -m "feat: initial project setup for team collaboration"
    git branch -M main
    git remote add origin <GitHubリポジトリのURL>
    git push -u origin main
    ```

#### 1.8. ブランチ保護ルールの設定

1.  GitHub リポジトリの `Settings` > `Branches` で`main`ブランチの保護ルールを設定し、直接の push を禁止します。

---

### 2. もう 1 名のメンバーが行う作業

#### 2.1. プロジェクトのクローン

```bash
git clone <GitHubリポジトリのURL>
cd <リポジトリ名>
```

#### 2.2. フロントエンドの依存関係インストール

```Bash
# ルートディレクトリで実行
pnpm install
```

#### 2.3. バックエンドの環境構築

```Bash

cd packages/backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

#### 2.4. バックエンドの環境変数設定

共有されているテンプレートをコピーして、自分用の.env ファイルを作成します。

```Bash

cp .env.example .env
```

作成した.env ファイルを開き、自分の API キーなどを設定します。

### 3. 全員での最終動作確認

## 基本的な環境起動・停止コマンドまとめ

以下に、どのディレクトリで実行するかも含めた、各サーバーの起動・停止コマンドをまとめました。

### 実行場所:

全てのコマンドは、プロジェクトのルートディレクトリ (ai-recipe-app) で実行します。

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
# 仮想環境を有効化
source packages/backend/venv/bin/activate

# FastAPI サーバーを起動
python3 -m uvicorn packages.backend.main:app --reload

# scriptにまとめた場合上記２つのコマンドを以下のひとつのコマンドで実行できる
pnpm dev:backend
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
