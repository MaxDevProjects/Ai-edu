from fastapi import APIRouter

router = APIRouter(prefix='/journal', tags=['journal'])


@router.get('/')
def list_journal_entries():
  # TODO: retourner les entrées depuis la DB
  return []
