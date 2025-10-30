from fastapi import APIRouter

from .template1 import about_us1, we_in_numbers

v1_router = APIRouter(tags=["template1"])

v1_router.include_router(we_in_numbers.router, tags=["template1"])
v1_router.include_router(about_us1.router, tags=["template1"])
