"""Settings loaded from environment variables (or a local .env file)."""
import os

from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "")
if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN is not set. Copy .env.example to .env and fill it in.")

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

# YooKassa (optional): without credentials the payment buttons report an error
YOOKASSA_SHOP_ID = os.getenv("YOOKASSA_SHOP_ID", "")
YOOKASSA_SECRET_KEY = os.getenv("YOOKASSA_SECRET_KEY", "")
# E-mail used for fiscal receipts
RECEIPT_EMAIL = os.getenv("RECEIPT_EMAIL", "receipts@example.com")
