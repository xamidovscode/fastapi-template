from fastapi import Depends, APIRouter
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_session
from app.schemas.schemas1.we_in_numbers import WeInNumbersResponse, WeInNumbersUpdateCreate
from app.crud.crud1.we_in_numbers import win_crud

router = APIRouter()

@router.get('/we-in-numbers/', response_model=list[WeInNumbersResponse])
async def get_we_in_numbers_list(
        db: AsyncSession = Depends(get_session)
):
    return await win_crud.get_multi(db=db)


@router.post('/we-in-numbers/', response_model=WeInNumbersResponse)
async def create_we_in_numbers(
        data: WeInNumbersUpdateCreate,
        db: AsyncSession = Depends(get_session)
):
    return await win_crud.create(db=db, body=data)


@router.patch('/we-in-numbers/{id}', response_model=WeInNumbersResponse)
async def update_we_in_numbers(
        id: int, data: WeInNumbersUpdateCreate, db: AsyncSession = Depends(get_session)
):
    return await win_crud.update(id=id, data=data, db=db)


@router.delete('/we-in-numbers/{id}', response_model=WeInNumbersResponse)
async def delete_we_in_numbers(
        id: int, db: AsyncSession = Depends(get_session)
):
    return await win_crud.remove(id=id, db=db)

