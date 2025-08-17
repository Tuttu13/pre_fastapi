import pytest
import os
from app.config import Settings


def debug_print_env():
    """デバッグ用：環境変数を出力"""
    print("\n=== Debug Info ===")
    print(f"PYTEST_RUNNING: {os.environ.get('PYTEST_RUNNING', 'Not set')}")
    print(f"Current working directory: {os.getcwd()}")
    print(f"Files in current directory: {os.listdir('.')}")
    if os.path.exists('.env'):
        print("Found .env file")
    if os.path.exists('.env.vscode'):
        print("Found .env.vscode file")
    print("==================\n")


def test_settings_default_values():
    """設定のデフォルト値をテスト"""
    # デバッグ情報を出力（必要に応じてコメントアウト）
    # debug_print_env()
    
    # 環境変数とファイルの影響を受けないようにする
    original_pytest_running = os.environ.get("PYTEST_RUNNING")
    
    try:
        # PYTEST_RUNNINGを一時的に無効化
        if "PYTEST_RUNNING" in os.environ:
            del os.environ["PYTEST_RUNNING"]
        
        # 環境ファイルを読み込まない設定でインスタンス作成
        from pydantic_settings import SettingsConfigDict
        
        class TestSettings(Settings):
            model_config = SettingsConfigDict(
                env_file=None,
                env_file_encoding="utf-8",
                case_sensitive=False,
                extra="ignore"
            )
        
        settings = TestSettings()
        
        assert settings.app_name == "FastAPI CRUD Application"
        assert settings.app_version == "1.0.0"
        assert settings.debug is False
        assert settings.host == "0.0.0.0"
        assert settings.port == 8000
        assert settings.algorithm == "HS256"
        assert settings.access_token_expire_minutes == 30
        
    finally:
        # 元の環境変数を復元
        if original_pytest_running is not None:
            os.environ["PYTEST_RUNNING"] = original_pytest_running


def test_settings_from_env_vars():
    """環境変数からの設定読み込みをテスト"""
    # 環境変数を設定
    os.environ["APP_NAME"] = "Test App"
    os.environ["DEBUG"] = "true"
    os.environ["PORT"] = "9000"
    
    try:
        settings = Settings()
        assert settings.app_name == "Test App"
        assert settings.debug is True
        assert settings.port == 9000
    finally:
        # 環境変数をクリーンアップ
        os.environ.pop("APP_NAME", None)
        os.environ.pop("DEBUG", None)
        os.environ.pop("PORT", None)


def test_settings_database_url():
    """データベースURL設定のテスト"""
    settings = Settings()
    assert "postgresql://" in settings.database_url or "sqlite://" in settings.database_url


def test_settings_cors_origins():
    """CORS設定のテスト"""
    settings = Settings()
    assert isinstance(settings.allowed_origins, list)
    assert len(settings.allowed_origins) > 0
