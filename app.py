import os
import urllib.request
from flask import Flask, jsonify
import redis

app = Flask(__name__)

redis_host = os.getenv("REDIS_HOST", "redis")
greeting = os.getenv("GREETING", "Witaj w Docker Compose!")
gui_internal_url = os.getenv("GUI_INTERNAL_URL", "http://redis-gui:8081")
gui_public_url = os.getenv("GUI_PUBLIC_URL", "http://localhost:8081")

cache = redis.Redis(host=redis_host, port=6379, decode_responses=True)


def gui_available():
    # Panel odblokowuje się dopiero, gdy serwis redis-gui działa (jest dobrze dopisany w compose.yaml)
    try:
        urllib.request.urlopen(gui_internal_url, timeout=0.5).close()
        return True
    except Exception:
        return False


@app.route("/")
def index():
    count = cache.incr("hits")
    panel = ""
    if gui_available():
        panel = f"""
        <div class="panel">
            <h2>Panel Redis &#10003; <small>(redis-gui działa)</small></h2>
            <p>Klucz <span class="badge">hits</span> = <strong id="live">{count}</strong></p>
            <p><small>Podgląd na żywo — wartość rośnie tylko przy odświeżeniu strony.
            Dane możesz obejrzeć w <a href="{gui_public_url}" target="_blank">Redis Commanderze</a>.</small></p>
        </div>
        <script>
            setInterval(async () => {{
                const r = await fetch("/api/hits");
                document.getElementById("live").textContent = (await r.json()).hits;
            }}, 1000);
        </script>
        """
    return f"""
    <!doctype html>
    <html lang="pl">
    <head>
        <meta charset="utf-8">
        <title>Docker Compose Demo</title>
        <style>
            body {{ font-family: system-ui, sans-serif; max-width: 600px; margin: 4rem auto; padding: 0 1rem; line-height: 1.6; }}
            .badge {{ background: #eef2ff; color: #1e40af; padding: 0.2rem 0.6rem; border-radius: 6px; font-family: monospace; }}
            .panel {{ border: 2px solid #16a34a; background: #f0fdf4; border-radius: 10px; padding: 0.5rem 1.2rem; margin-top: 2rem; }}
        </style>
    </head>
    <body>
        <h1>{greeting}</h1>
        <p>Ta strona została odwiedzona <strong>{count}</strong> razy.</p>
        <p>Licznik zapisany w kontenerze <span class="badge">{redis_host}:6379</span>.</p>
        {panel}
    </body>
    </html>
    """


@app.route("/api/hits")
def api_hits():
    return jsonify(hits=int(cache.get("hits") or 0))



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
