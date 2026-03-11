# config/settings.py
from dotenv import load_dotenv
from pathlib import Path
import os

class Settings:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            load_dotenv(dotenv_path=Path('.') / '.env')
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        # -------------------------
        # OpenCart DB
        # -------------------------
        self.OPENCART_DB_HOST = os.getenv("OPENCART_DB_HOST")
        self.OPENCART_DB_PORT = int(os.getenv("OPENCART_DB_PORT", 3306))
        self.OPENCART_DB_NAME = os.getenv("OPENCART_DB_NAME")
        self.OPENCART_DB_USER = os.getenv("OPENCART_DB_USER")
        self.OPENCART_DB_PASSWORD = os.getenv("OPENCART_DB_PASSWORD")
        self.OPENCART_DB_PREFIX = os.getenv("OPENCART_DB_PREFIX", "oc_")

        # -------------------------
        # Amazon SP-API (Seller)
        # -------------------------
        self.AMAZON_CLIENT_ID = os.getenv("AMAZON_CLIENT_ID")
        self.AMAZON_CLIENT_SECRET = os.getenv("AMAZON_CLIENT_SECRET")
        self.AMAZON_REFRESH_TOKEN = os.getenv("AMAZON_REFRESH_TOKEN")
        self.AMAZON_MARKETPLACE_ID = os.getenv("AMAZON_MARKETPLACE_ID")
        self.AMAZON_REGION = os.getenv("AMAZON_REGION", "EU")
        self.AMAZON_SANDBOX = os.getenv("AMAZON_SANDBOX", "false").lower() == "true"
        self.AMAZON_SHIPPING_TEMPLATE_ID = os.getenv("AMAZON_SHIPPING_TEMPLATE_ID")
        self.AMAZON_SELLER_ID = os.getenv("AMAZON_SELLER_ID")

        # -------------------------
        # Sync Settings
        # -------------------------
        self.SYNC_DRY_RUN = os.getenv("SYNC_DRY_RUN", "false").lower() == "true"
        self.LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
        self.SYNC_BATCH_SIZE = int(os.getenv("SYNC_BATCH_SIZE", 50))

    def __repr__(self):
        return f"<Settings region={self.AMAZON_REGION} dry_run={self.SYNC_DRY_RUN}>"
