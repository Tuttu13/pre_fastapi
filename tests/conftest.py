import pytest
import os
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient

# テスト実行フラグを設定
os.environ["PYTEST_RUNNING"] = "1"

from app.database import get_db
from app.models import Base
from app.main import app
from app.config import settings

# テスト用にPostgreSQLデータベースを使用
SQLALCHEMY_DATABASE_URL = settings.database_url

engine = create_engine(SQLALCHEMY_DATABASE_URL)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture
def client():
    # テスト用にテーブルを作成
    Base.metadata.create_all(bind=engine)
    with TestClient(app) as c:
        yield c
    # テスト後にテーブルをクリーンアップ
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def db_session():
    # テスト用にテーブルを作成
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        # テスト後にテーブルをクリーンアップ
        Base.metadata.drop_all(bind=engine)
