from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.services.ai.report_service import generate_monthly_report
from app.security.auth_dependencies import get_current_user
from app.models_tables.user import User


router = APIRouter(
    prefix="/ai/report",
    tags=["AI Reports"]
)

@router.post("/monthly", status_code=status.HTTP_200_OK)
async def get_monthly_report(
        db: AsyncSession = Depends(get_db),
        current_user: User = Depends(get_current_user)
):

        report = await generate_monthly_report(db)
        return {"report": report}