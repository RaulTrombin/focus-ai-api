# Focus AI API

FastAPI + MySQL + SQLModel.

## Arrancar

```bash
# 1. MySQL
docker compose up -d

# 2. Ambiente Python
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 3. Configuração
cp .env.example .env   # ajusta se necessário

# 4. API
fastapi dev app/main.py
```

Docs interativas: http://localhost:8000/docs

## Estrutura

```
app/
  main.py         # app FastAPI + lifespan (cria tabelas)
  config.py       # settings via .env
  db.py           # engine + sessão (SessionDep)
  models/         # modelos SQLModel (tabela + schemas)
  routers/        # endpoints
```

## Adicionar um novo modelo

1. Cria `app/models/<nome>.py` com uma classe `table=True`.
2. Importa-o em `app/models/__init__.py` (para o `create_all` o detetar).
3. Cria o router em `app/routers/` e regista-o em `app/main.py`.

> As tabelas são criadas automaticamente no arranque. Para alterar tabelas já existentes, adiciona o Alembic para gerir migrações.
