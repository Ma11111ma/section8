# packages/backend/database.py

import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

# .envファイルから環境変数を読み込む
load_dotenv()

SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL")
if not SQLALCHEMY_DATABASE_URL:
    raise ValueError("DATABASE_URL is not set")

# Base は先に宣言しておく
Base = declarative_base()

# engine/session は関数経由で作成するようにする
def get_engine():
    if not SQLALCHEMY_DATABASE_URL:
        raise ValueError("DATABASE_URL is not set")
    return create_engine(SQLALCHEMY_DATABASE_URL)

def get_session():
    print("➡️ DEBUG: get_session called. Attempting to create DB session.")
    engine = get_engine()
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = SessionLocal()
    print("デバッグ：DBsessionの作成に成功しました")
    try:
        yield db
    finally:
        print("⬅️ DEBUG: Closing DB session.")
        db.close()