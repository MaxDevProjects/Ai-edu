import httpx
from fastapi import APIRouter, Depends
from pydantic import BaseModel

from ia_household.core.config import get_settings

router = APIRouter()


class PersonalizeRequest(BaseModel):
  household_id: str
  blueprint: dict


@router.post('/personalize')
async def personalize(payload: PersonalizeRequest, settings = Depends(get_settings)):
  # TODO: récupérer les embeddings du foyer et adapter le blueprint
  async with httpx.AsyncClient(base_url=settings.ollama_base_url, timeout=60) as client:
    # TODO: envoyer un prompt contextualisé
    _ = client
  return {
    'household_id': payload.household_id,
    'blueprint': payload.blueprint,
    'notes': 'Personnalisation à implémenter'
  }
