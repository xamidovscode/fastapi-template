from typing import Generic, Optional, Type, TypeVar

from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from pydantic import BaseModel
from app.db.base import Base

ModelType = TypeVar("ModelType", bound=Base)
CreateSchemaType = TypeVar("CreateSchemaType", bound=BaseModel)
UpdateSchemaType = TypeVar("UpdateSchemaType", bound=BaseModel)


class CRUDBase(Generic[ModelType, CreateSchemaType, UpdateSchemaType]):
    def __init__(self, model: Type[ModelType]):
        self.model = model

    async def get(self, db: AsyncSession, id: int) -> Optional[ModelType]:
        result = await db.execute(select(self.model).where(self.model.id == id))
        return result.scalar_one_or_none()

    async def get_multi(self, db: AsyncSession, skip: int = 0, limit: int = 100):
        result = await db.execute(select(self.model).offset(skip).limit(limit))
        return result.scalars().all()

    async def create(self, db: AsyncSession, body: CreateSchemaType):
        obj = self.model(**body.dict())
        db.add(obj)
        await db.commit()
        await db.refresh(obj)
        return obj

    async def update(
        self,
            id: int,
            db: AsyncSession,
            data: UpdateSchemaType
    ) -> ModelType:
        db_obj = await self.get(db, id)
        if not db_obj:
            raise HTTPException(status_code=404, detail=f"{self.model.__name__} not found")

        for field, value in data.dict(exclude_unset=True).items():
            setattr(db_obj, field, value)

        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def remove(self, db: AsyncSession, id: int):
        obj = await self.get(db, id)
        if obj:
            await db.delete(obj)
            await db.commit()

        else:
            raise HTTPException(status_code=404, detail=f"{self.model.__name__} not found")
        return obj