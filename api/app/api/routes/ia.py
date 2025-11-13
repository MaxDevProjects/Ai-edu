import httpx
from fastapi import APIRouter, Depends

from app.core.config import get_settings

router = APIRouter(prefix='/ia', tags=['ia'])


@router.get('/global/ping')
async def ping_global(settings = Depends(get_settings)):
  async with httpx.AsyncClient(base_url=settings.ia_global_url, timeout=10) as client:
    response = await client.get('/health')
    return response.json()


@router.get('/household/ping')
async def ping_household(settings = Depends(get_settings)):
  async with httpx.AsyncClient(base_url=settings.ia_household_url, timeout=10) as client:
    response = await client.get('/health')
    return response.json()
