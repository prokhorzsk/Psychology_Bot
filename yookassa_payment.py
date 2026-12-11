"""Thin async wrapper around the YooKassa SDK."""
import asyncio
import logging
import uuid

from yookassa import Configuration, Payment

from config import YOOKASSA_SECRET_KEY, YOOKASSA_SHOP_ID

logger = logging.getLogger(__name__)

if YOOKASSA_SHOP_ID and YOOKASSA_SECRET_KEY:
    Configuration.account_id = YOOKASSA_SHOP_ID
    Configuration.secret_key = YOOKASSA_SECRET_KEY


def _configured() -> bool:
    return bool(YOOKASSA_SHOP_ID and YOOKASSA_SECRET_KEY)


async def create_payment(amount: int, description: str, email: str, bot_username: str, user_id: int):
    """Create a redirect payment and return the YooKassa payment object (or None)."""
    if not _configured():
        logger.warning("YooKassa is not configured: set YOOKASSA_SHOP_ID and YOOKASSA_SECRET_KEY")
        return None
    payload = {
        "amount": {"value": f"{amount:.2f}", "currency": "RUB"},
        "confirmation": {"type": "redirect", "return_url": f"https://t.me/{bot_username.lstrip('@')}"},
        "capture": True,
        "description": description,
        "metadata": {"user_id": str(user_id)},
        "receipt": {
            "customer": {"email": email},
            "items": [{
                "description": description,
                "quantity": "1.00",
                "amount": {"value": f"{amount:.2f}", "currency": "RUB"},
                "vat_code": 1,
            }],
        },
    }
    try:
        return await asyncio.to_thread(Payment.create, payload, str(uuid.uuid4()))
    except Exception:
        logger.exception("YooKassa payment creation failed")
        return None


async def get_payment_info(payment_id: str):
    """Return the current payment object or None on error."""
    if not _configured():
        return None
    try:
        return await asyncio.to_thread(Payment.find_one, payment_id)
    except Exception:
        logger.exception("YooKassa payment lookup failed")
        return None
