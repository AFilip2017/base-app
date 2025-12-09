import logging
import time

import aiohttp
from aiohttp import ContentTypeError

from core.models import User
from core.schemas.user import UserRead, UserRegisteredNotification

log = logging.getLogger(__name__)

WEBHOOK_URL = "http://localhost:8000/api/webhooks/user-created"


async def send_new_user_notification(user: User) -> None:
    wh_data = UserRegisteredNotification(
        user=UserRead.model_validate(user),
        ts=int(time.time()),
    ).model_dump()
    log.info("Notify user created with data: %s", wh_data)
    async with aiohttp.ClientSession() as session:
        async with session.post(WEBHOOK_URL, json=wh_data) as response:
            try:
                data = await response.json()
                log.info("Sent webhook, got response: %s", data)
            except ContentTypeError:
                text = await response.text()
                log.warning(
                    "Webhook non-JSON response (%s): %s",
                    response.status,
                    text,
                )
