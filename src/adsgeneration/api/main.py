from fastapi import APIRouter
from adsgeneration.api.routes import products, models
from adsgeneration.models import HealthStatus

api_router = APIRouter()
api_router.include_router(products.router)
api_router.include_router(models.router)


@api_router.get(
    "/",
    tags=["health-checks"]
)
def health_check() -> HealthStatus:

    return HealthStatus(
        llm_api_status=True,
        llm_api_auth=True,
        app_running_status=True
    )
