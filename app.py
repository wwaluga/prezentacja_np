import os
from flask import Flask
import redis

app = Flask(__name__)

# Łączymy się z drugim kontenerem po jego nazwie serwisu z pliku compose.yaml ("redis")
redis_host = os.getenv("REDIS_HOST", "redis")
greeting = os.getenv("GREETING", "Czesc UJ!")

cache = redis.Redis(host=redis_host, port=6379, decode_responses=True)


@app.route("/")
def index():
    count = cache.incr("hits")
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
    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
