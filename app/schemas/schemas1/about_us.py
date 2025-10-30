from pydantic import BaseModel

class AboutUs1Create(BaseModel):
    title: str
    desc: str
    tenant_id: str
    image_path: str

    class Config:
        orm_mode = True