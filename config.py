from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    # App
    app_name: str = "SmartDocumentSystem"

    # Flask
    flask_host: str = os.getenv("FLASK_HOST", "127.0.0.1")
    flask_port: int = int(os.getenv("FLASK_PORT", "5000"))
    flask_debug: bool = os.getenv("FLASK_DEBUG", "0") == "1"

    # Database (placeholders)
    mysql_host: str = os.getenv("DB_HOST", "127.0.0.1")
    mysql_port: int = int(os.getenv("DB_PORT", "3306"))
    mysql_user: str = os.getenv("DB_USER", "root")
    mysql_password: str = os.getenv("DB_PASSWORD", "")
    mysql_name: str = os.getenv("DB_NAME", "smart_documents")

    # Crypto/PKI paths
    base_dir: str = os.path.dirname(os.path.abspath(__file__))
    keys_dir: str = os.path.join(base_dir, "keys")
    certificates_dir: str = os.path.join(base_dir, "certificates")
    storage_dir: str = os.path.join(base_dir, "storage")
    logs_dir: str = os.path.join(base_dir, "logs")

    # Storage subfolders
    documents_dir: str = os.path.join(storage_dir, "documents")
    encrypted_dir: str = os.path.join(storage_dir, "encrypted")
    preview_dir: str = os.path.join(storage_dir, "preview")

    # Uploads
    uploads_incoming_dir: str = os.path.join(base_dir, "uploads", "incoming")


settings = Settings()
