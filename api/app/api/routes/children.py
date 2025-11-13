from fastapi import APIRouter

router = APIRouter(prefix='/children', tags=['children'])


@router.get('/')
def list_children():
  return []
