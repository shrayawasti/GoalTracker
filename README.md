# GoalTracker

A mobile-friendly Django app for people who want to adapt a goal's daily or weekly plan as they learn what gets in the way. The starter supports sign-in and creating and listing your own goals.

## Run locally

Install Python 3.12 and Docker with Compose. From the repository root on macOS or Linux, run the following commands.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Generate local settings once per checkout, before starting PostgreSQL. The database volume retains its original password.

```sh
python - <<'PY'
from pathlib import Path
from secrets import token_urlsafe

with Path(".env").open("x") as f:
    f.write(f"DJANGO_SECRET_KEY={token_urlsafe(48)}\n")
    f.write(f"POSTGRES_PASSWORD={token_urlsafe(32)}\n")
    f.write("DJANGO_DEBUG=1\n")
PY
```

In each new shell, activate the virtual environment and load the settings. If port 5432 is occupied, add `POSTGRES_PORT=5433` to .env before loading it.

```sh
source .venv/bin/activate
set -a
source .env
set +a
docker compose up -d --wait db
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000 and sign in with the local account you created. Add a goal and refresh the page. Use `docker compose stop` to stop the database between sessions.

## Verify changes

With the database running and the environment loaded, run:

```sh
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test
```

## Project layout

- `config/` contains Django settings and URL routes.
- `goals/` contains the goal model, migration, form, view, templates, CSS and ownership tests.
- `compose.yaml` starts PostgreSQL for local development.

## First product milestone

Give one goal an editable recurring action. Let its owner record a blocker, review a suggested change and accept or dismiss it. A pending suggestion must leave the current plan intact. Start with a deterministic example so the full interaction can be tested before connecting an AI provider.
