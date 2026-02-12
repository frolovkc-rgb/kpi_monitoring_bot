# KPI Monitoring Bot (Telegram)

## 🇷🇺 Описание
KPI Monitoring Bot — Telegram-бот для мониторинга маркетинговых и продуктовых метрик
по рекламным источникам **Facebook Ads** и **Google Ads**.

## Возможности
- Загрузка дневных CSV-отчётов
- Расчёт CR и CAC
- Сравнение с предыдущим днём
- Настраиваемые алерты
- Общение на русском языке

## Формат данных (CSV)
```
date,source,clicks,conversions,cost
2026-02-01,facebook,1200,34,280.5
2026-02-02,google,980,29,260.0
```

## Команды
- /start
- /help
- /settings — настройка порогов алертов

## Стек
- Python
- python-telegram-bot
- pandas

## Запуск
```bash
pip install -r requirements.txt
export BOT_TOKEN=your_token_here
python main.py
```