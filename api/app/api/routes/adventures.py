from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models import entities
from app.schemas.adventures import AdventureCreateRequest, AdventureResponse
from app.services import adventures as adventure_service

router = APIRouter(prefix='/adventures', tags=['adventures'])


@router.post('/create', response_model=AdventureResponse, status_code=201)
def create_adventure(payload: AdventureCreateRequest, db: Session = Depends(get_db)):
  # TODO: utiliser authentification pour récupérer household_id
  household_id = 'demo-household'
  adventure = adventure_service.create_adventure(db, household_id, payload)

  # TODO: orchestrer la génération IA via ia-global + ia-household
  blueprint = {
    'narration': 'Préparez vos sacs, nous filons vers les volcans !',
    'mini_games': [
      {
        'id': 'quiz-1',
        'type': 'quiz',
        'prompt': 'Quelle est la température du magma ?'
      }
    ]
  }
  adventure = adventure_service.store_ai_blueprint(db, adventure.id, blueprint)

  return AdventureResponse(
    id=adventure.id,
    title=adventure.title,
    subject=adventure.subject,
    theme=adventure.theme,
    mini_games=blueprint['mini_games']
  )


@router.get('/play/{adventure_id}')
def play_adventure(adventure_id: str, db: Session = Depends(get_db)):
  adventure = db.get(entities.Adventure, adventure_id)
  if not adventure:
    raise HTTPException(status_code=404, detail='Adventure not found')
  return adventure.payload
