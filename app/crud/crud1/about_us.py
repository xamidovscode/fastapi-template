
from app.models.landing_1 import AboutUs1
from app.schemas.schemas1.about_us import AboutUs1Create
from app.crud.base import CRUDBase


class CRUDAboutUs1(CRUDBase[AboutUs1, AboutUs1Create, AboutUs1Create]):
    pass


crud_about_us = CRUDAboutUs1(AboutUs1)

