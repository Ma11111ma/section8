from fastapi import FastAPI

# FastAPIアプリケーションのインスタンスを作成
app = FastAPI()

# ルートエンドポイントを定義
@app.get("/")
def read_root():
    return {"Hello": "World"}