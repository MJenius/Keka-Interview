# FastAPI interview starter

A small, process-local API starter with one example endpoint. Data is held in memory and resets on restart. Run one server process; multiple workers do not share the store.

## Setup (PowerShell)

From this folder:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

If `py -3` is unavailable, use `python -m venv .venv` instead. Open `http://127.0.0.1:8000/docs` for the built-in API documentation.

## Example

`POST http://127.0.0.1:8000/api/sample`

Request JSON:

```json
{"name": "Rajeev"}
```

Response (`201 Created`):

```json
{"id": 1, "name": "Rajeev", "message": "Hello, Rajeev!"}
```

Missing or incorrectly typed fields return `422`; an empty or whitespace-only name returns `400`.

## Files

- `app/main.py`: application creation, console logging, route registration.
- `app/routes.py`: HTTP endpoint and HTTP error mapping.
- `app/models.py`: request and response schemas.
- `app/services.py`: example business logic.
- `app/storage.py`: in-memory dictionary and ID counter.
- `requirements.txt`: runtime dependencies.

For the interview problem, edit the schemas in `models.py`, replace the example logic in `services.py`, and add or adjust endpoints in `routes.py`.
