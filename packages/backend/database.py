# packages/backend/database.py

import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

# .envファイルから環境変数を読み込む
load_dotenv()

SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL")


# Base は先に宣言しておく
Base = declarative_base()

# engine/session は関数経由で作成するようにする
def get_engine():
    if not SQLALCHEMY_DATABASE_URL:
        raise ValueError("DATABASE_URL is not set")
    return create_engine(SQLALCHEMY_DATABASE_URL)

def get_session():
    engine = get_engine()
    return sessionmaker(autocommit=False, autoflush=False, bind=engine)()