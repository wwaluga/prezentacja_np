# Docker Compose — Demo i Ćwiczenie (I rok Informatyki)

Prosty stack złożony z dwóch kontenerów komunikujących się w jednej sieci wewnętrznej Dockera:
- **`web`** — aplikacja webowa w Pythonie (Flask) wystawiona na porcie `8080`.
- **`redis`** — baza klucz–wartość w pamięci RAM przechowująca licznik odwiedzin.

## 1. Uruchomienie (Live Demo)

```bash
# Zbudowanie obrazu i uruchomienie obu kontenerów w tle
docker compose up -d --build

# Sprawdzenie statusu kontenerów
docker compose ps

# Podgląd wspólnych logów
docker compose logs -f
```

Otwórz w przeglądarce: **http://localhost:8080** i odśwież stronę kilka razy.

### Dowód komunikacji po nazwie serwisu
Wejdź do kontenera `web` i sprawdź, że nazwa `redis` rozwiązuje się na jego adres IP w sieci Dockera:

```bash
docker compose exec web ping -c 2 redis
```

### Zatrzymanie i sprzątanie
```bash
docker compose down
```

---

## 2. Ćwiczenie dla studentów

1. **Zmiana konfiguracji przez zmienną środowiskową:**
   W pliku `compose.yaml` zmień wartość `GREETING` w sekcji `environment` serwisu `web` (bez edytowania pliku `app.py`), a następnie uruchom ponownie:
   ```bash
   docker compose up -d
   ```
   Odśwież stronę w przeglądarce i sprawdź efekt.

2. **Dodanie trzeciego serwisu:**
   Dopisz do `compose.yaml` nowy serwis o nazwie `whoami` korzystający z obrazu `traefik/whoami`:
   ```yaml
   whoami:
     image: traefik/whoami
     ports:
       - "8081:80"
   ```
   Podnieś stack (`docker compose up -d`) i z wnętrza kontenera `web` odpytaj nowy serwis bezpośrednio po jego nazwie:
   ```bash
   docker compose exec web wget -qO- http://whoami
   ```

3. **Bonus (trwałość stanu):**
   Zrestartuj wyłącznie kontener aplikacji (`docker compose restart web`) i sprawdź w przeglądarce, czy licznik odwiedzin w Redisie przetrwał restart.
