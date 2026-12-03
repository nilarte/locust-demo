# Locust Demo

A minimal demo: 3 simulated users hit one endpoint in parallel.

- `app.py` – tiny Flask server with `GET /hello` (sleeps 50–200 ms to simulate work)
- `locustfile.py` – Locust user that calls `/hello` once per second

## Run

```bash
pip install -r requirements.txt
```

Terminal 1 – start the server:

```bash
python app.py
```

Terminal 2 – run Locust with 3 parallel users for 30 seconds:

```bash
locust -f locustfile.py --host http://localhost:5000 --users 3 --spawn-rate 3 --run-time 30s --headless
```

Or drop `--headless` (and the other flags) and open http://localhost:8089 to use the web UI with live charts.

## What to expect

- ~3 requests/second (3 users × 1 request/second each)
- 0 failures
- Response times around 50–200 ms
