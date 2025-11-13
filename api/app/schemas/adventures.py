from typing import List, Optional
from pydantic import BaseModel


class AdventureCreateRequest(BaseModel):
  subject: str
  theme: str
  child_ids: List[str]
  duration: int
  location: str
  material: Optional[str] = None


class MiniGameSchema(BaseModel):
  id: str
  type: str
  prompt: str
  options: Optional[List[str]] = None
  answer: Optional[str] = None


class AdventureResponse(BaseModel):
  id: str
  title: str
  subject: str
  theme: str
  mini_games: List[MiniGameSchema]
