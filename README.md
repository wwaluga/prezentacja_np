# Docker Compose — Demo i Ćwiczenie (I rok Informatyki)

Prosty stack złożony z kontenerów komunikujących się w jednej sieci wewnętrznej Dockera:
- **`web`** — aplikacja webowa w Pythonie (Flask) wystawiona na porcie `4368`.
- **`redis`** — baza klucz–wartość w pamięci RAM przechowująca licznik odwiedzin.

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

1. **Zmiana konfiguracji przez zmienną środowiskową:**
   W pliku `compose.yaml` zmień wartość `GREETING` w sekcji `environment` serwisu `web` (bez edytowania pliku `app.py`), a następnie uruchom ponownie:

   ```bash
   docker compose up -d
   ```

   Odśwież stronę w przeglądarce i sprawdź efekt.

2. **Dodanie trzeciego serwisu (`whoami`):**
   Dopisz do `compose.yaml` nowy serwis o nazwie `whoami` korzystający z obrazu `traefik/whoami`:

   ```yaml
   whoami:
     image: traefik/whoami
   ```

   Podnieś stack (`docker compose up -d`) i odśwież stronę http://localhost:4368 — na stronie pojawi się identyfikator (hostname) nowego kontenera pobrany po wewnętrznej sieci Dockera.

3. **Bonus (trwałość stanu i skalowanie):**
   - Zrestartuj wyłącznie kontener aplikacji (`docker compose restart web`) i sprawdź w przeglądarce, czy licznik odwiedzin w Redisie przetrwał restart.
   - Uruchom 3 instancje serwisu `whoami` (`docker compose up -d --scale whoami=3`) i odśwież stronę kilka razy, obserwując zmianę ID kontenera (wbudowany load balancing DNS Dockera).
