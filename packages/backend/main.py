from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm

# 作成したモジュールと、DBセッション取得関数、スキーマをインポート
import crud
import auth
import schemas
from database import get_session 

# FastAPIアプリケーションのインスタンスを作成
app = FastAPI()

# エンドポイント定義
@app.get("/")
def read_root():
    return {"message": "FastAPIは起動しています🚀🎵"}

@app.post("/users/register", response_model=schemas.User)
def register_user(user: schemas.UserCreate, db: Session = Depends(get_session)):
    #1:メアドの重複チェック
    db_user = crud.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(
            status_code = status.HTTP_400_BAD_REQUEST,
            detail="このメールアドレスはすでに使用されています"
        )

    # 2.パスワードのハッシュ化
    # ハッシュ化とは：元のデータを不規則な文字列に置換する処理
    hashed_password = auth.get_password_hash(user.password)

    # 3. DBにユーザーを保存
    return crud.create_user(db=db, user=user, hashed_password=hashed_password)

@app.post("/users/login")
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db:Session=Depends(get_session)):
    print(f"➡️ DEBUG: /users/login endpoint reached for user: {form_data.username}")
    # メールアドレスでユーザーを検索
    user = crud.get_user_by_email(db, email=form_data.username)

    # 2. ユーザーが存在しない、またはパスワードが間違っている場合
    if not user or not auth.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="メールアドレスまたはパスワードが正しくありません",
            headers={"WWW-Authenticate": "Bearer"},
        )
    # 3. JWTを生成
    access_token = auth.create_access_token(
        data={"sub": user.email}
    )

    # 4. トークンを返す
    return {"access_token": access_token, "token_type": "bearer"}