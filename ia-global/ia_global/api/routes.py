import httpx
from fastapi import APIRouter, Depends
from pydantic import BaseModel

from ia_global.core.config import get_settings

router = APIRouter()


class PromptRequest(BaseModel):
  subject: str
  theme: str
  context: dict


@router.post('/generate')
async def generate_prompt(payload: PromptRequest, settings = Depends(get_settings)):
  # TODO: affiner les prompts pour l'IA globale
  prompt = f"Crée une aventure sur {payload.theme} pour travailler {payload.subject}."
  async with httpx.AsyncClient(base_url=settings.ollama_base_url, timeout=60) as client:
    # TODO: intégrer un vrai appel au modèle
    _ = client  # placeholder pour linting
  return {
    'prompt': prompt,
    'mini_games': [
      { 'id': 'quiz-1', 'type': 'quiz', 'prompt': 'Question générée par IA' }
    ]
  }
