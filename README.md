# Silero TTS API

REST-сервис синтеза русской речи. Silero v5.5 + автостресс + GPU/CPU.

## ⚡ Быстрый старт

```bash
# Локально (порт 8001 по умолчанию)
pip install -e .
cp .env.example .env
uvicorn app.main:app --host 127.0.0.1 --port 8001 --reload
```
# Docker GPU
docker compose up --build -d

# Docker CPU
docker compose -f docker-compose.yml -f docker-compose.cpu.yml up --build -d
```

## 📝 API

### `POST /v1/tts`
```bash
curl -X POST http://localhost:8001/v1/tts \
  -H "Content-Type: audio/wav" \
  -H "Content-Type: application/json" \
  -d '{"text": "Привет, мир!", "speaker": "aidar"}' \
  -o output.wav
```

### `GET /v1/voices`
Голоса (v5_ru): `aidar`, `baya`, `kseniya`, `xenia`, `eugene`

> Примечание: модель v5_5_ru поддерживает 10+ голосов (irina, ruslan, natasha и др.).
> Для переключения на v5_5_ru нужно скачать модель и обновить config.py.

### `GET /health`
Проверка загрузки модели

## 📊 Мониторинг

### `GET /metrics`
Prometheus метрики:
- `tts_requests_total` — запросы по endpoint/status
- `tts_synthesis_seconds` — задержка синтеза (гистограмма)
- `tts_audio_size_bytes` — размер аудио (гистограмма)
- `tts_errors_total` — ошибки по типу

```bash
curl http://localhost:8001/metrics
```

## 🚦 Rate Limiting

| Endpoint | Лимит |
|----------|-------|
| POST /v1/tts | 30 req/min на IP |
| POST /v1/tts-stream | 10 req/min на IP |

Превышение → HTTP 429 с JSON detail.

## 🎙️ Streaming

### `POST /v1/tts-stream`
Синтез в MP3 192kbps (chunked transfer).
- Голос: только `aidar`
- Макс: 500 символов
- Content-Type: `audio/mpeg`

```bash
curl -X POST http://localhost:8001/v1/tts-stream \
  -H "Content-Type: application/json" \
  -d '{"text": "Тест стриминга", "speaker": "aidar"}' \
  -o output.mp3
```

## 🔧 Режимы

| Режим |DEVICE|Скорость/100 слов|Память|Голоса|
|-------|------|----------------|------|------|
| GPU | `cuda:0` | 0.5–1s | 2.5 GB VRAM | 5 голосов (v5_ru) |
| CPU | `cpu` + JIT | 2–4s | RAM | 5 голосов (v5_ru) |
| CPU | `cpu` + 8 threads | 1.5–3s | RAM | 5 голосов (v5_ru) |

## 📋 Чек-лист готовности

- [x] Автоопределение GPU
- [x] CPU-режим с JIT
- [x] CORS middleware
- [x] Request logging
- [x] Валидация текста
- [x] Валидация голоса
- [x] WAV response (не JSON)
- [x] LRU-кэш
- [x] Graceful shutdown
- [x] Docker GPU/CPU
- [x] .gitignore
- [x] 16 unit-тестов
- [x] Prometheus метрики
- [x] Rate limiting
- [x] Streaming TTS
- [x] Multiple speakers (5 голосов: aidar, baya, kseniya, xenia, eugene)

## 📁 Структура

```
app/
  main.py        — FastAPI + lifespan + CORS + metrics endpoint
  api.py         — Роуты /v1/tts, /tts-stream, /voices, /health
  engine.py      — Загрузка моделей (GPU/CPU)
  pipeline.py    — Синтез (async + executor)
  validators.py  — Валидация текста/голоса (изолирована)
  metrics.py     — Prometheus метрики + rate limiter
  config.py      — Настройки (.env)
tests/
  test_validation.py  — 16 тестов валидации
  test_api.py         — Тесты API (mock)
```
