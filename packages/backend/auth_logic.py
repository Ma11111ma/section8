# 認証関連のロジック、パスワードのハッシュ化に関する関数のファイル
from datetime import datetime, timedelta, timezone
from jose import JWTError, jwt
from passlib.context import CryptContext

from config import settings


# パスワードのハッシュ化と検証を行うためのコンテキストを作成
# "bcrypt"は安全で推奨されるハッシュ化アルゴリズムのひとつ
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password:str, hashed_password: str):
    """平文パスワードとハッシュ化済みパスワードを比較検証する"""
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str):
    """平文のパスワードを受け取り、そのハッシュ値を返す"""
    return pwd_context.hash(password)

def create_access_token(data: dict):
    """JWTアクセストークンを生成する"""
    to_encode = data.copy()
    # トークンの有効期限を設定
    print(settings)
    expire =datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp":expire})
    # JWTをエンコード
    encoded_jwt =jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM
    )
    return encoded_jwt