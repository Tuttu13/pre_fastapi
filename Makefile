.PHONY: test test-cov test-html clean install

# 仮想環境のPythonパス
PYTHON := ./.venv/bin/python
PIP := ./.venv/bin/pip

# テスト実行
test:
	$(PYTHON) -m pytest tests/ -v

# カバレッジ付きテスト実行
test-cov:
	$(PYTHON) -m pytest tests/ --cov=app --cov-report=term-missing

# HTMLカバレッジレポート生成
test-html:
	$(PYTHON) -m pytest tests/ --cov=app --cov-report=html --cov-report=term-missing
	@echo "Coverage report generated in htmlcov/index.html"

# カバレッジレポートをブラウザで開く
coverage-open: test-html
	xdg-open htmlcov/index.html

# 依存関係インストール
install:
	$(PIP) install -e .[test]

# クリーンアップ
clean:
	rm -rf htmlcov/
	rm -rf .coverage
	rm -rf coverage.xml
	rm -rf .pytest_cache/
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

# Docker関連
docker-build:
	docker compose build

docker-up:
	docker compose up -d

docker-down:
	docker compose down

docker-logs:
	docker compose logs -f web

# PostgreSQLでテスト実行（既存のDocker環境使用）
test-postgres: docker-up
	@echo "Waiting for database to be ready..."
	sleep 15
	@echo "Running tests with PostgreSQL..."
	$(PYTHON) -m pytest tests/ --cov=app --cov-report=term-missing
	
# PostgreSQLでカバレッジ付きテスト
test-postgres-cov: docker-up
	@echo "Waiting for database to be ready..."
	sleep 15
	@echo "Running tests with PostgreSQL and coverage..."
	$(PYTHON) -m pytest tests/ --cov=app --cov-report=html --cov-report=term-missing

# 全体テスト（PostgreSQL）
test-all: test-postgres docker-down

# 設定関連
show-config:
	$(PYTHON) -c "from app.config import settings; import json; print(json.dumps(settings.model_dump(), indent=2, default=str))"

setup-env:
	cp .env.example .env
	@echo "Please edit .env file with your actual configuration values"
