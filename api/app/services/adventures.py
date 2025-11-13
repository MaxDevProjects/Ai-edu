import uuid
from typing import Any, Dict

from sqlalchemy.orm import Session

from app.models import entities
from app.schemas.adventures import AdventureCreateRequest


def create_adventure(db: Session, household_id: str, payload: AdventureCreateRequest) -> entities.Adventure:
  adventure = entities.Adventure(
    id=str(uuid.uuid4()),
    household_id=household_id,
    title=f"Mission {payload.theme}",
    subject=payload.subject,
    theme=payload.theme,
    context={
      'duration': payload.duration,
      'location': payload.location,
      'material': payload.material,
      'children': payload.child_ids
    },
    status='pending'
  )
  db.add(adventure)
  db.commit()
  db.refresh(adventure)
  return adventure


def store_ai_blueprint(db: Session, adventure_id: str, blueprint: Dict[str, Any]) -> entities.Adventure:
  adventure = db.get(entities.Adventure, adventure_id)
  if not adventure:
    raise ValueError('Adventure not found')
  adventure.payload = blueprint
  adventure.status = 'ready'
  db.add(adventure)
  db.commit()
  db.refresh(adventure)
  return adventure
