# Мониторинг конкурентов — AI-ассистент

MVP для анализа конкурентной среды: текст, изображения и парсинг сайтов с вызовом моделей OpenAI.

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)
![OpenAI](https://img.shields.io/badge/OpenAI-API-purple.svg)

## Описание

- **Анализ текста** — сильные/слабые стороны, УТП, рекомендации, резюме
- **Анализ изображений** — баннеры, скриншоты, упаковка; визуальный стиль и инсайты
- **Парсинг сайта** — загрузка страницы, скриншот и анализ через vision (нужен Chrome)
- **История** — до 10 последних запросов в `history.json`

## Быстрый старт

### 1. Окружение и зависимости

```bash
cd <корень_проекта>
python -m venv .venv

# Windows:
.venv\Scripts\activate
# Linux / macOS:
source .venv/bin/activate

pip install -r requirements.txt
```

### 2. Переменные окружения

В корне создайте файл `.env`:

```env
# Обязательно для AI
OPENAI_API_KEY=sk-...

# Опционально: модели (по умолчанию gpt-4o-mini)
OPENAI_MODEL=gpt-4o-mini
OPENAI_VISION_MODEL=gpt-4o-mini

# Опционально: нестандартный endpoint (Azure и т.п.)
# OPENAI_BASE_URL=https://api.openai.com/v1

# Опционально: хост и порт API
# API_HOST=0.0.0.0
# API_PORT=8000
```

Ключ: [OpenAI API keys](https://platform.openai.com/api-keys).

### 3. Запуск backend

Из корня проекта (чтобы находились `backend/`, `frontend/`, `.env`):

```bash
python run.py
```

Или напрямую:

```bash
python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

- Веб-интерфейс: http://localhost:8000  
- Swagger: http://localhost:8000/docs  
- ReDoc: http://localhost:8000/redoc  

## Десктоп (PyQt6)

Те же функции через HTTP к запущенному backend:

| Каталог | Описание |
|---------|----------|
| `desktop/` | Исходники PyQt6-клиента |
| `competitors_qt/` | Отдельная сборка; исполняемый файл **`dist/competitors.exe`** (см. `competitors.spec`) |

Перед запуском клиента сервер должен быть доступен (по умолчанию `http://127.0.0.1:8000`). Другой URL:

```text
COMPETITORS_API_URL=http://host:port
```

Сборка `competitors.exe` (из `competitors_qt`, нужны `PyQt6`, `pyinstaller`):

```bash
cd competitors_qt
pip install -r requirements.txt
pyinstaller --noconfirm competitors.spec
```

## Структура проекта

```
├── backend/                 # FastAPI, сервисы OpenAI / парсер / история
├── frontend/                # Статика веб-UI
├── desktop/                 # PyQt6-клиент
├── competitors_qt/          # PyQt6 + PyInstaller → competitors.exe
├── run.py                   # Удобный запуск uvicorn
├── requirements.txt
├── history.json             # Создаётся при работе
├── docs.md                  # Доп. описание API
└── README.md
```

## API (кратко)

| Метод | Назначение |
|-------|------------|
| `POST /analyze_text` | Текст конкурента (мин. ~10 символов) |
| `POST /analyze_image` | Файл: PNG, JPEG, GIF, WEBP |
| `POST /parse_demo` | JSON `{"url": "..."}` — Selenium + скриншот + анализ |
| `GET /history` | Последние записи |
| `DELETE /history` | Очистка истории |
| `GET /health` | Проверка доступности |

Подробнее: [docs.md](docs.md) и `/docs` после запуска.

## Технологии

- **Backend:** FastAPI, Uvicorn, Pydantic, python-dotenv  
- **AI:** официальный OpenAI API (`openai` SDK), модели задаются в `.env`  
- **Парсинг сайтов:** Selenium, webdriver-manager, скриншот страницы  
- **Разбор HTML:** BeautifulSoup, lxml  
- **Веб-UI:** HTML, CSS, JS  
- **Клиенты:** PyQt6, requests  

## Требования

- Python 3.9+ (в проекте проверялось на 3.14)
- Действующий **OPENAI_API_KEY**
- Для **`/parse_demo`:** установленный **Google Chrome** (Chromium) на машине, где работает backend
- Сеть для OpenAI и загрузки страниц

## Лицензия

MIT License
