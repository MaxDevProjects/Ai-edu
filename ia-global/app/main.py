from fastapi import FastAPI

from ia_global.api.routes import router

app = FastAPI(title='IA Global')
app.include_router(router)


@app.get('/health')
def health():
  return { 'status': 'ia-global-ok' }
