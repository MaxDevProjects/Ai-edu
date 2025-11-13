from fastapi import APIRouter

from . import adventures, auth, children, ia, journal

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(children.router)
api_router.include_router(adventures.router)
api_router.include_router(journal.router)
api_router.include_router(ia.router)
