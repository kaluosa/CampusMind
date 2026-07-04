from fastapi import APIRouter, Depends

from app.statistics.service import StatisticsService
from utils.auth import require_admin

router = APIRouter(prefix="/api/statistics", tags=["statistics"])


@router.get("/overview")
def overview(current_user=Depends(require_admin)):
    summary = StatisticsService.summary()
    counts = StatisticsService.type_ratio()
    trend = StatisticsService.monthly_trend()
    return {"code": 0, "message": "查询成功", "data": {"summary": summary, "type_ratio": counts, "trend": trend}}
