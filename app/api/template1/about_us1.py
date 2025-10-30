from fastapi import Depends, APIRouter
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud.crud1.about_us import crud_about_us
from app.db.session import get_session
from app.schemas.schemas1.about_us import AboutUs1Create

router = APIRouter()

@router.get("/about-us/", response_model=list[AboutUs1Create])
async def get_about_us(db: AsyncSession = Depends(get_session)):
    return await crud_about_us.get_multi(db=db)


@router.post("/about-us/", response_model=AboutUs1Create)
async def create_about_us(user_data: AboutUs1Create, db: AsyncSession = Depends(get_session)):
    return await crud_about_us.create(db=db, body=user_data)

