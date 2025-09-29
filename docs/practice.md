# GitHub チーム開発フロー練習

本格的な開発に着手する前に、まずは GitHub を使ったチーム開発の一連の流れを体験してみましょう。この練習を通して、コンフリクトを恐れずに開発を進められるようになりましょう！

**目標**: 担当 A さん、B さんそれぞれがプルリクエストを作成・マージし、お互いの変更をローカル環境に反映させる。

---

### Step 1: 担当 A さんのターン 🚀

#### 1-1. ブランチの作成と変更

まず、担当 A さんが作業用のブランチを作成し、簡単なファイルを追加します。

```bash
# 最新のmainブランチにいることを確認
git checkout main
git pull origin main

# 練習用のブランチを作成して移動
git checkout -b feature/practice-a

# 自分の名前でファイルを作成
echo "Hello from A" > a.txt

# 変更をコミット
git add a.txt
git commit -m "feat: Add A's practice file"
```

#### 1-2. プッシュとプルリクエストの作成

次に、変更を GitHub にプッシュし、プルリクエスト（PR）を作成します。

```Bash

# 作成したブランチをGitHubにプッシュ
git push origin feature/practice-a
```

1. GitHub のリポジトリページにアクセスすると、「feature/practice-a had recent pushes」という通知が表示されるので、Compare & pull request ボタンをクリックします。
2. PR のタイトルと内容を確認し、右側の Reviewers から担当 B さんを選択します。

3. `Create pull request` ボタンをクリックして PR を作成します。

### Step 2: 担当 B さんのターン (レビューとマージ) 🧐

#### 2-1. PR のレビューとマージ

担当 B さんは、担当 A さんから依頼された PR をレビューして、問題がなければマージします。

1. GitHub の Pull requests タブから、担当 A さんが作成した PR を開きます。
2. Files changed タブで変更内容を確認します。
3. 問題がなければ Conversation タブに戻り、Review changes -> Approve を選択して承認します。
4. Merge pull request ボタンをクリックし、マージを完了させます。
5. マージ後、不要になったブランチを削除するために Delete branch ボタンをクリックします。

#### Step 3: 全員のターン (ローカルの同期) 🔄

担当 A さんの変更が main ブランチに取り込まれました。次はお互いのローカル環境を最新の状態に更新します。

**担当 A さん、担当 B さん両方が実行してください。**

```Bash

# main ブランチに移動

git checkout main

# GitHub 上の最新の main ブランチの内容をローカルに持ってくる

git pull origin main
```

## ls コマンドなどを実行し、ローカルに a.txt が作成されていれば成功です！

### Step 4: 役割交代！

今度は、担当 B さんが PR を作成し、担当 A さんがレビューする流れを同じようにやってみましょう。

**担当 B さん:** feature/practice-b ブランチを作成し、b.txt ファイルを追加して PR を作成します。レビュー担当者には担当 A さんを指定してください。

**担当 A さん:** 担当 B さんの PR をレビューし、マージします。

**全員:** 再度 git checkout main と git pull origin main を実行し、ローカルに b.txt が追加されたことを確認します。

お疲れ様でした！これで基本的なチーム開発の流れは完璧です。このフローを繰り返して開発を進めていきましょう！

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
-
