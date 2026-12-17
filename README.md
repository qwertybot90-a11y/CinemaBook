# CinemaBook — рефакторинг легаси-сервиса

## О проекте

CinemaBook — веб-приложение для просмотра фильмов и бронирования билетов в кино.

Цель проекта — выполнить рефакторинг старого монолитного приложения, улучшить архитектуру, читаемость и качество кода, а также добавить автоматическое тестирование.

## Технологии

- Python 3.13
- Flask
- HTML и CSS
- Pytest
- Playwright
- Ruff
- Pylint
- Radon
- Pre-commit
- Git и GitHub

## Структура проекта

```text
CinemaBook/
├── v1/
│   ├── main.py
│   ├── templates/
│   └── static/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── services.py
│   ├── storage.py
│   ├── templates/
│   └── static/
├── tests/
│   ├── test_cinema.py
│   └── test_e2e.py
├── .pre-commit-config.yaml
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Архитектура v2

- `models.py` — модели Movie и Booking на основе dataclass.
- `services.py` — бизнес-логика, расчёт стоимости билетов и скидок.
- `storage.py` — хранение и получение бронирований.
- `main.py` — Flask-приложение и обработка HTTP-запросов.
- `templates/` — HTML-шаблоны.
- `static/` — CSS-стили.

Бронирования хранятся в оперативной памяти и сбрасываются после перезапуска приложения.

## Что изменилось после рефакторинга

| Критерий | v1 — до | v2 — после |
|---|---|---|
| Архитектура | Монолитная | Модульная |
| Python-модули | 1 | 5 |
| Бизнес-логика | В одном файле | В сервисном слое |
| Модели данных | Отсутствовали | Dataclass |
| Хранение | Внутри монолита | Отдельный модуль |
| Ruff | 0 замечаний | 0 замечаний |
| Pylint | 9.06/10 | 10.00/10 |
| Максимальная сложность Radon | 10 (B) | 5 (A) |
| Unit-тесты | Не было | 10 |
| E2E-тесты | Не было | 2 |

## Тестирование

Для проверки проекта используются Pytest и Playwright.

Всего реализовано 12 тестов:

- 10 Unit-тестов — проверка расчётов, скидок, валидации и хранения бронирований.
- 2 E2E-теста — проверка открытия главной страницы и работы формы бронирования.

Запуск всех тестов:

```powershell
python -m pytest -v
```

## Проверка качества кода

Используется Ruff:

```powershell
python -m ruff check .
python -m ruff format --check .
```

Проверка Pylint:

```powershell
python -m pylint app
```

Измерение сложности:

```powershell
python -m radon cc v1/main.py -s
python -m radon cc app -s
```

## Quality Gate

Перед каждым Git-коммитом автоматически запускается Pre-commit.

Настроены проверки:

- Ruff lint — поиск ошибок кода.
- Ruff format — проверка форматирования.
- Pytest — запуск Unit-тестов.

Если проверка не проходит, коммит блокируется.

Запуск всех проверок вручную:

```powershell
pre-commit run --all-files
```

## Установка и запуск

Установить зависимости:

```powershell
python -m pip install -r requirements.txt
```

Установить браузер Chromium для Playwright:

```powershell
python -m playwright install chromium
```

Запустить приложение:

```powershell
python -m app.main
```

Открыть в браузере:

http://127.0.0.1:5000

## Результат

В результате выполнен рефакторинг легаси-приложения CinemaBook:

- Монолитная архитектура разделена на модули.
- Добавлены модели данных и сервисный слой.
- Реализованы Unit- и E2E-тесты.
- Улучшены показатели качества кода.
- Настроен автоматический Quality Gate.
- Работа организована через Git-ветки, Issues и Pull Requests.