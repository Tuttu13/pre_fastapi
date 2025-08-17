# FastAPI CRUD Application

PostgreSQLとDockerを使用したFastAPI CRUD APIアプリケーション

## 機能

- ✅ FastAPI を使用した RESTful API
- ✅ PostgreSQL データベース連携
- ✅ SQLAlchemy ORM
- ✅ Docker & Docker Compose 対応
- ✅ 包括的なテストスイート (96% カバレッジ)
- ✅ 環境変数設定管理
- ✅ UV パッケージマネージャー
- ✅ VS Code デバッグ設定
- ✅ CORS 対応

## 技術スタック

- **Backend**: FastAPI, SQLAlchemy, Pydantic
- **Database**: PostgreSQL
- **Testing**: pytest, pytest-cov
- **Package Manager**: UV
- **Containerization**: Docker, Docker Compose
- **Development**: VS Code with debugging support

## セットアップ

### 必要条件

- Python 3.11+
- Docker & Docker Compose
- UV (推奨) または pip

### インストール

1. リポジトリをクローン
```bash
git clone <repository-url>
cd fastapi-crud
```

2. 環境変数ファイルを設定
```bash
cp .env.example .env
# .envファイルを編集して適切な値を設定
```

3. 依存関係をインストール (UVを使用)
```bash
uv venv
source .venv/bin/activate  # Linux/Mac
# または .venv\Scripts\activate  # Windows
uv pip install -e .[test]
```

### 起動方法

#### Docker を使用
```bash
# Docker Compose で起動
make docker-up
# または
docker compose up -d

# ログ確認
make docker-logs
```

#### ローカル環境で起動
```bash
# 仮想環境を有効化
source .venv/bin/activate

# データベースを起動 (Docker)
docker compose up -d db

# FastAPI サーバーを起動
uvicorn app.main:app --reload
```

### API エンドポイント

- **GET** `/` - ルートエンドポイント
- **GET** `/health` - ヘルスチェック
- **POST** `/items/` - アイテム作成
- **GET** `/items/{id}` - アイテム取得
- **PUT** `/items/{id}` - アイテム更新
- **DELETE** `/items/{id}` - アイテム削除
- **GET** `/items/` - アイテム一覧取得

### API ドキュメント

サーバー起動後、以下のURLでAPIドキュメントを確認できます：

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## テスト

### 全テスト実行
```bash
# SQLite でテスト実行
make test

# PostgreSQL でテスト実行
make test-postgres

# カバレッジレポート付きテスト
make test-cov
```

### 個別テスト実行
```bash
# 特定のテストファイル
pytest tests/test_api.py -v

# 特定のテスト関数
pytest tests/test_api.py::test_create_item_endpoint -v
```

### VS Code でのデバッグ

1. VS Code でプロジェクトを開く
2. F5 キーを押してデバッグ設定を選択
3. ブレークポイントを設定してデバッグ実行

## 開発

### よく使うコマンド

```bash
# 設定確認
make show-config

# カバレッジレポートを HTML で生成
make test-html

# Docker 環境のクリーンアップ
make docker-down

# 依存関係のインストール
make install

# ファイルのクリーンアップ
make clean
```

### 環境設定

- `.env` - 本番環境設定
- `.env.test` - テスト環境設定
- `.env.vscode` - VS Code テスト発見用設定
- `.env.example` - 設定テンプレート

## プロジェクト構造

```
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI アプリケーション
│   ├── config.py        # 環境設定
│   ├── database.py      # データベース接続
│   ├── models.py        # SQLAlchemy モデル
│   ├── schemas.py       # Pydantic スキーマ
│   └── crud.py          # CRUD 操作
├── tests/
│   ├── __init__.py
│   ├── conftest.py      # テスト設定
│   ├── test_api.py      # API エンドポイントテスト
│   ├── test_config.py   # 設定テスト
│   └── test_crud.py     # CRUD 操作テスト
├── .vscode/
│   ├── launch.json      # デバッグ設定
│   ├── settings.json    # VS Code 設定
│   └── tasks.json       # タスク設定
├── docker-compose.yml   # Docker Compose 設定
├── Dockerfile          # Docker イメージ設定
├── pyproject.toml      # プロジェクト設定
├── Makefile           # 便利コマンド
└── README.md          # このファイル
```

## ライセンス

MIT License

## 貢献

1. このリポジトリをフォーク
2. 機能ブランチを作成 (`git checkout -b feature/amazing-feature`)
3. 変更をコミット (`git commit -m 'Add amazing feature'`)
4. ブランチにプッシュ (`git push origin feature/amazing-feature`)
5. プルリクエストを作成
