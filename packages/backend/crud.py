# DBの操作（読み取りや書き込み）を担当する関数をまとめるファイル

from sqlalchemy.orm import Session
import models
import schemas

def get_user_by_email(db: Session, email: str):
    """メールアドレスからユーザーを取得する"""
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate, hashed_password: str):
    """ハッシュ化されたパスワードを使って新規ユーザーを作成する"""
    db_user = models.User(email=user.email, hashed_password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user