# Clinical Agent

## Run locally

Requires Python 3.10 or newer.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Keep that command running in the Codespace terminal. Make sure port `8000` is forwarded in the Codespaces **Ports** tab. The API is available at <http://127.0.0.1:8000> inside the Codespace; from your computer, use the forwarded `https://…-8000.app.github.dev` URL. Check the endpoint with:

```bash
curl http://127.0.0.1:8000/health
```

The health endpoint responds with `{"status":"ok"}`. Interactive API documentation is available at <http://127.0.0.1:8000/docs>.

Set `FRONTEND_ORIGIN` to the frontend's origin to configure CORS. It defaults to `http://localhost:3000`.

## Run tests

Install pytest in the active environment, then run the test suite:

```bash
python -m pip install pytest
python -m pytest
```

To run only the draft endpoint tests:

```bash
python -m pytest -q app/draft_test.py
```
