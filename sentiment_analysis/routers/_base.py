from fastapi import APIRouter

from sentiment_analysis.routers.sentiment_router import router as sentiment_router
from sentiment_analysis.routers.register_user_router import router as register_user_router
router = APIRouter(prefix="/api/v1")

router.include_router(sentiment_router, prefix="/sentiment", tags=["Sentiment Analysis"])

router.include_router(register_user_router,prefix="/register",tags=["User Registration"])


