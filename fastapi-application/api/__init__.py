from fastapi import APIRouter

from core.config import settings
from .api_v1 import router as router_api_v1
from .webhooks import webhooks_router

router = APIRouter(prefix=settings.api.prefix)

router.include_router(router_api_v1)
router.include_router(webhooks_router, prefix="/webhooks")