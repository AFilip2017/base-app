from fastapi_users.authentication import AuthenticationBackend

from .strategy import get_database_strategy
from core.authentication.transport import BearerTransport

authentication_backend = AuthenticationBackend(
    name="access-tokens-db",
    transport=BearerTransport,
    get_strategy=get_database_strategy,
)