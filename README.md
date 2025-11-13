# Les GnoMades – Hub familial d'aventures éducatives

Stack dockerisée pour le MVP : Nuxt 3 (PWA) + FastAPI + microservices IA et LLM local.

## Démarrage

```bash
docker compose up --build
```

Services inclus :
- `frontend` Nuxt 3 + Tailwind (PWA, Pinia, offline ready)
- `api` FastAPI + PostgreSQL + Redis + MinIO
- `ia-global` orchestrateur des prompts
- `ia-household` personnalisation locale
- `llm` (Ollama) pour charger un modèle FR (ex: mistral:instruct)
- `db`, `redis`, `minio`

Copier les fichiers `.env.example` en `.env` pour chaque service.
