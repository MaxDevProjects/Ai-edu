from datetime import datetime
from typing import List
from pydantic import BaseModel


class JournalEntry(BaseModel):
  id: str
  adventure_id: str
  date: datetime
  emotions: List[str]
  skills: List[str]
  notes: str | None = None
