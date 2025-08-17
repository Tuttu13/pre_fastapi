from typing import Optional
import os
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """アプリケーション設定クラス"""
    
    # アプリケーション設定
    app_name: str = Field(default="FastAPI CRUD Application", description="アプリケーション名")
    app_version: str = Field(default="1.0.0", description="アプリケーションバージョン")
    debug: bool = Field(default=False, description="デバッグモード")
    
    # データベース設定
    database_url: str = Field(
        default="postgresql://user:password@localhost:5432/fastapi_db",
        description="データベース接続URL"
    )
    
    # サーバー設定
    host: str = Field(default="0.0.0.0", description="サーバーホスト")
    port: int = Field(default=8000, description="サーバーポート")
    
    # セキュリティ設定
    secret_key: str = Field(
        default="your-secret-key-change-this-in-production",
        description="セキュリティキー"
    )
    algorithm: str = Field(default="HS256", description="JWTアルゴリズム")
    access_token_expire_minutes: int = Field(default=30, description="アクセストークン有効期限（分）")
    
    # CORS設定
    allowed_origins: list[str] = Field(
        default=["http://localhost:3000", "http://localhost:8080"],
        description="CORS許可オリジン"
    )
    
    # ログ設定
    log_level: str = Field(default="INFO", description="ログレベル")
    log_format: str = Field(
        default="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        description="ログフォーマット"
    )
    
    # テスト設定
    test_database_url: Optional[str] = Field(
        default="sqlite:///./test.db",
        description="テスト用データベースURL"
    )
    
    model_config = SettingsConfigDict(
        env_file=".env.vscode" if os.getenv("PYTEST_RUNNING") == "1" else ".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )


# グローバル設定インスタンス
settings = Settings()
