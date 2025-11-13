from pydantic import BaseModel, Field
from typing import List, Optional


class ChildBase(BaseModel):
  id: str
  name: str = Field(alias='first_name')
  cycle: str
  interests: List[str]
  avatar_color: str

  class Config:
    populate_by_name = True


class AdventureBase(BaseModel):
  id: str
  title: str
  subject: str
  theme: str
  status: str
  progress: Optional[int] = 0
