# Phase 4 Change History

## 2026-09-18

- **What changed:** Pinned `bcrypt` to `4.0.1` for compatibility with `passlib==1.7.4` and validated the bcrypt 72-byte password limit in `UserCreate`.
- **Why:** `bcrypt==5.0.0` removed the API Passlib uses and caused user creation to fail with a 500 error; overly long passwords would otherwise fail inside the hashing backend.
- **Rollback:** Restore the previous bcrypt requirement and remove the password validator if the project migrates away from Passlib.

- **What changed:** Corrected the `passlib` `CryptContext` options in `app/services/auth_service.py` from `schema`/`depricated` to `schemes`/`deprecated`.
- **Why:** Uvicorn could not import the application because `passlib` rejected the unknown `schema` keyword during startup.
- **Rollback:** Restore the previous keyword names in `app/services/auth_service.py` if reverting this startup fix.

## 2026-09-08

- **What changed:** Configured VS Code to use the project virtual environment at `${workspaceFolder}\\.venv\\Scripts\\python.exe` and removed the system environment-manager override.
- **Why:** Pylance could not resolve `alembic` and other declared dependencies because it was analyzing the workspace with a Python interpreter outside the project `.venv`.
- **Rollback:** Remove the `python.defaultInterpreterPath` entry from `.vscode/settings.json` and restore the previous `python-envs.defaultEnvManager` setting if needed.

- **What changed:** Updated `migrations/env.py` to load `.env` before reading `DATABASE_URL`; generated `migrations/versions/fdff2388e87c_create_user_table.py`.
- **Why:** Alembic failed during autogeneration because `DATABASE_URL` was defined in `.env` but was not loaded by the migration environment.
- **Rollback:** Remove the `load_dotenv()` call and delete the generated revision if the migration should be regenerated later.
