# アーキテクチャ図

このアプリケーションは、フロントエンドとバックエンドを分離した構成（ヘッドレス）を採用します。

```mermaid

graph TD
    subgraph "ユーザー環境"
        User[👤 ユーザー] --> Browser[🌐 ブラウザ<br>(Nuxt.js / Vue.js)]
    end

    subgraph "サーバー環境 (クラウド or ローカル)"
        Browser -- HTTPS/APIリクエスト --> APIServer[🚀 Web/APIサーバー<br>(FastAPI / Python)]
        APIServer -- SQL --> DB[(🐘 データベース<br>PostgreSQL on Docker)]
        APIServer -- APIリクエスト --> OpenAIApi[🤖 OpenAI API]
        APIServer -- APIリクエスト --> GeminiApi[✨ Gemini API]
    end

    style User fill:#d4f0f0
    style Browser fill:#c9e4e4
    style APIServer fill:#fce3b5
    style DB fill:#ffcbb3
    style OpenAIApi fill:#d7c7f0
    style GeminiApi fill:#d7c7f0

```
