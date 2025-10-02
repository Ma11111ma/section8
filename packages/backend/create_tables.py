from database import engine, Base
import models  # ← modelsをインポートしてテーブル情報を読み込む

Base.metadata.create_all(bind=engine)
print("テーブル作成完了")