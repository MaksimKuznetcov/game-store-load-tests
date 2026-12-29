# GameStore Load Tests

Нагрузочное тестирование учебного веб-приложения [GameStore](https://github.com/MaksimKuznetcov/game-store-app).

## Стек
* Python 3.13
* Locust (сценарии на `HttpUser`, профили нагрузки через `LoadTestShape`)

## Что внутри

* `scenarios/buyer.py` — основной сценарий: регистрация, логин, пополнение кошелька, просмотр каталога и покупка ключей.
* `scenarios/race_condition.py` — тест на гонку данных при одновременной покупке игры с остатком 5 штук.
* `shapes.py` — профили нагрузки `load`, `stress` и `spike`.
* `LOAD_PROFILE.md` — описание сценариев, профилей и целевых метрик.

## Локальный запуск

1. Запустите приложение и PostgreSQL из репозитория game-store-app:
   ```bash
   docker compose up -d --build
   ```

2. Склонируйте этот репозиторий и установите зависимости:
   ```bash
   git clone https://github.com/MaksimKuznetcov/game-store-load-tests.git
   cd game-store-load-tests
   py -3.13 -m venv .venv
   source .venv/Scripts/activate
   pip install -r requirements.txt
   ```

3. Запустите Locust:
   
   **Обычный запуск (настройка пользователей вручную в веб-интерфейсе):**
   ```bash
   locust -f locustfile.py --host=http://localhost:8000
   ```
   
   **Запуск с готовым профилем нагрузки (`load`, `stress`, `spike`):**
   ```bash
   # Linux / macOS / Git Bash
   LOAD_PROFILE=stress locust -f locustfile.py --host=http://localhost:8000

   # Windows CMD
   set LOAD_PROFILE=stress && locust -f locustfile.py --host=http://localhost:8000
   ```
   **Запуск проверки гонки данных (`race`):**
   ```bash
   set SCENARIO=race && locust -f locustfile.py --host=http://localhost:8000
   ```

>После запуска откройте `http://localhost:8089` для просмотра графиков в реальном времени.

## Отчетность (CI/CD)

Актуальный отчт: [Locust Load Report](https://maksimkuznetcov.github.io/game-store-load-tests/)

> При пуше в `main` или ручном запуске через **Run workflow** (с выбором сценария и профиля нагрузки) генерируется HTML-отчёт Locust и публикуется на GitHub Pages.
