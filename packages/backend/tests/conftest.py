import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from main import app
from database import Base, get_session
import models

# テスト用のインメモリSQLiteデータベースを設定
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# テスト用のDBセッションを作成する関数
def override_get_session():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

# テストの実行前にDBテーブルを作成し、テスト後に破棄する
@pytest.fixture()
def session():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

# get_sessionの依存関係を、テスト用のDBセッションで上書き
app.dependency_overrides[get_session] = override_get_session


@pytest.fixture()
def client(session):
    # テストクライアントをセットアップ
    client = TestClient(app)
    yield client