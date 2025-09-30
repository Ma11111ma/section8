# packages/backend/alembic/env.py

import os
import sys
from logging.config import fileConfig

from alembic import context
from sqlalchemy import engine_from_config, pool
from dotenv import load_dotenv

# ---  設定関連をファイルの先頭にまとめる ---

# alembic/env.py の親ディレクトリ (packages/backend) を
# Pythonのモジュール検索パスに追加する
# これを 'from models import Base' より前に行うことが重要
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# .envファイルを読み込む
load_dotenv()

# Alembic Configオブジェクトを取得
config = context.config

# ---  .env のDB URLをAlembicの設定に反映させる ---
# これでAlembicコマンド自体が正しいDBを見るようになる
db_url = os.getenv("DATABASE_URL")
if db_url:
    config.set_main_option("sqlalchemy.url", db_url)
else:
    raise ValueError("DATABASE_URL is not set in the environment variables or .env file.")

# Pythonロギングの設定
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# --- 変更点 3: モデルのインポートとtarget_metadataの設定 ---
# パスを追加した後にモデルをインポートする
from models import Base  # models.py から Base をインポート
target_metadata = Base.metadata

# --- 以下は元のコードとほぼ同じ ---

def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode."""
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()