# Flask REST API — GET Reads, POST Writes

A tiny notes API in Flask showing the two verbs behind every app: **GET** returns the list, **POST** adds one and the server answers **201 Created**. No database, no API keys — the store is in memory and resets on restart.

## How it works

1. **GET /notes** — returns `{"notes": [...]}`.
2. **POST /notes** — send `{"text": "..."}`, get the new note back with status 201. Missing text returns 400.
3. **GET /notes/<id>** — one note, or 404 if it does not exist.
4. **GET /health** — `{"status": "ok"}`.

## Tech used

- Python + Flask

## How to run

```bash
pip install -r requirements.txt
python main.py
# then, in another terminal:
curl http://127.0.0.1:5000/notes
curl -X POST http://127.0.0.1:5000/notes -H "Content-Type: application/json" -d '{"text": "Hello API"}'
```

## Tests

```bash
python -m unittest
# or, with pytest installed:
pytest
```

## Related

- Daily AI skills videos: [@tensoricaisolutions](https://www.tiktok.com/@tensoricaisolutions)
