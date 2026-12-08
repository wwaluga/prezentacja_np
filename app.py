import os
import urllib.request
from flask import Flask
import redis

app = Flask(__name__)

redis_host = os.getenv("REDIS_HOST", "redis")
greeting = os.getenv("GREETING", "Czesc UJ!")
whoami_url = os.getenv("WHOAMI_URL", "http://whoami")

cache = redis.Redis(host=redis_host, port=6379, decode_responses=True)


def get_whoami_host():
    try:
        with urllib.request.urlopen(whoami_url, timeout=0.5) as resp:
            for line in resp.read().decode().splitlines():
                if line.startswith("Hostname:"):
                    return line.split(":", 1)[1].strip()
    except Exception:
        return "brak połączenia (dodaj serwis whoami w compose.yaml)"
    return "nieznany"


@app.route("/")
def index():
    count = cache.incr("hits")
    worker_id = get_whoami_host()
    return f"""
    <!doctype html>
    <html lang="pl">
    <head>
        <meta charset="utf-8">
        <title>Docker Compose Demo</title>
        <style>
            body {{ font-family: system-ui, sans-serif; max-width: 600px; margin: 4rem auto; padding: 0 1rem; line-height: 1.6; }}
            .badge {{ background: #eef2ff; color: #1e40af; padding: 0.2rem 0.6rem; border-radius: 6px; font-family: monospace; }}
        </style>
    </head>
    <body>
        <h1>{greeting}</h1>
        <p>Ta strona została odwiedzona <strong>{count}</strong> razy.</p>
        <p>Licznik zapisany w kontenerze <span class="badge">{redis_host}:6379</span>.</p>
        <p>Odpowiedź z serwisu whoami (ID kontenera): <span class="badge">{worker_id}</span></p>
    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
