from pydantic import BaseModel


class WeInNumbersBase(BaseModel):
    icon: str
    key: str
    value: str

class WeInNumbersUpdateCreate(WeInNumbersBase):
    pass

class WeInNumbersResponse(WeInNumbersBase):
    id: int

    class Config:
        orm_mode = True
