# Docker Compose — Demo i Ćwiczenie (I rok Informatyki)

Prosty stack złożony z kontenerów komunikujących się w jednej sieci wewnętrznej Dockera:
- **`web`** — aplikacja webowa w Pythonie (Flask) wystawiona na porcie `4368`.
- **`redis`** — baza klucz–wartość w pamięci RAM przechowująca licznik odwiedzin (klucz `hits`).

## 1. Uruchomienie

```bash
# Zbudowanie obrazu i uruchomienie kontenerów w tle
docker compose up -d --build

# Sprawdzenie statusu kontenerów
docker compose ps

# Podgląd wspólnych logów
docker compose logs -f
```

Otwórz w przeglądarce: http://localhost:4368 i odśwież stronę kilka razy.

## 2. Ćwiczenie

### Zadanie 1: Zmiana konfiguracji przez zmienną środowiskową

W pliku `compose.yaml` zmień wartość `GREETING` w sekcji `environment` serwisu `web` (**bez** edytowania `app.py`), a następnie przeładuj stack:

```bash
docker compose up -d
```

Odśwież stronę http://localhost:4368 i sprawdź efekt.

### Zadanie 2: Dodanie trzeciego serwisu (`redis-gui`)

Dopisz do `compose.yaml` serwis `redis-gui`:

```yaml
  redis-gui:
    image: rediscommander/redis-commander:latest
    ports:
      - "8081:8081"
    environment:
      REDIS_HOSTS: local:redis:6379
    depends_on:
      - redis
```

Uruchom stack (`docker compose up -d`), a następnie:

1. Wejdź na http://localhost:8081.
2. Znajdź klucz `hits` i zmień jego wartość w GUI (np. na `1000`).
3. Odśwież główną aplikację http://localhost:4368 — licznik powinien kontynuować od nowej wartości.

### Zadanie 3 (Bonus): Trwałość stanu

Zrestartuj wyłącznie kontener aplikacji:

```bash
docker compose restart web
```

Odśwież http://localhost:4368 i sprawdź, czy licznik odwiedzin zapisany w Redisie przetrwał restart.
