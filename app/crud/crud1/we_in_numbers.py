from app.crud.base import CRUDBase
from app.models.landing_1 import WeInNumbers
from app.schemas.schemas1.we_in_numbers import *

class WeInNumbersCRUD(CRUDBase[WeInNumbers, WeInNumbersUpdateCreate, WeInNumbersUpdateCreate]):
    pass


win_crud = WeInNumbersCRUD(WeInNumbers)

