# packages/backend/main.py
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from routers import recipes

#CORS用のミドルウェア
from fastapi.middleware.cors import CORSMiddleware

# アプリ内モジュール
import crud
import auth
import schemas
from database import get_session
from dependencies import get_current_user

# ==== FastAPI アプリ作成 ====
app = FastAPI()

# レシピルーター
app.include_router(recipes.router)

# --- ↓ CORSミドルウェアの設定を追加 ---
origins = [
    "http://localhost:3000",  # フロントエンドのURL
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==== レシピ生成ルーターを登録（ここを追加）====
# /generate-recipe を直下に生やす場合
from routers.recipes import router as recipes_router
app.include_router(recipes_router)
# もし /recipes 配下にまとめたい場合は↓に変える
# app.include_router(recipes_router, prefix="/recipes")

# ==== 既存エンドポイント ====
@app.get("/")
def read_root():
    return {"message": "FastAPIは起動しています🚀🎵"}

@app.post("/users/register", response_model=schemas.User)
def register_user(user: schemas.UserCreate, db: Session = Depends(get_session)):
    # 1. メアドの重複チェック
    db_user = crud.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="このメールアドレスはすでに使用されています"
        )
    # 2. パスワードのハッシュ化
    hashed_password = auth.get_password_hash(user.password)
    # 3. DBにユーザーを保存
    return crud.create_user(db=db, user=user, hashed_password=hashed_password)

@app.post("/users/login")
def login_for_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_session)
):
    print(f"➡️ DEBUG: /users/login endpoint reached for user: {form_data.username}")
    # 1. メールアドレスでユーザーを検索
    user = crud.get_user_by_email(db, email=form_data.username)

    # 2. 存在しない/パスワード不一致
    if not user or not auth.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="メールアドレスまたはパスワードが正しくありません",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # 3. JWTを生成
    access_token = auth.create_access_token(data={"sub": user.email})

    # 4. トークン返却
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/users/me", response_model=schemas.User)
async def read_users_me(current_user: schemas.User = Depends(get_current_user)):
    """
    ログイン中のユーザー情報を取得する。
    このエンドポイントは認証が必要です。
    """
    return current_user