# 認証関連のロジック、パスワードのハッシュ化に関する関数のファイル
from passlib.context import CryptContext

# パスワードのハッシュ化と検証を行うためのコンテキストを作成
# "bcrypt"は安全で推奨されるハッシュ化アルゴリズムのひとつ
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password: str):
    """平文のパスワードを受け取り、そのハッシュ値を返す"""
    return pwd_context.hash(password)