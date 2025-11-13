from fastapi import FastAPI

from ia_household.api.routes import router

app = FastAPI(title='IA Household')
app.include_router(router)


@app.get('/health')
def health():
  return { 'status': 'ia-household-ok' }
