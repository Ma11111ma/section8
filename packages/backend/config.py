from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # .env を読み込む設定。未知のキーは無視
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    APP_ENV: str = "local"
    AI_PROVIDER: str = "mock"

    OPENAI_API_KEY: str | None = None
    OPENAI_MODEL: str = "gpt-4.1-mini"

    GEMINI_API_KEY: str | None = None
    GEMINI_MODEL: str = "gemini-1.5-flash"

    # --- ログイン機能で必要な設定 ---
    JWT_SECRET: str = "change_me"
    SECRET_KEY: str
    DATABASE_URL: str = "postgresql+psycopg2://app:app@localhost:5432/app"
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    JWT_ALGORITHM: str

settings = Settings()
