import requests
import json
import os
import re
from datetime import datetime, timedelta

import logging

logging.basicConfig(
    filename = 'converter.log',
    level = logging.INFO,
    format = '%(asctime)s - %(levelname)s - %(message)s'
)

CACHE_FILE = 'rates_cache.json'
CACHE_TTL_HOURS = 24

def validate_inputs(amount_str, from_curr, to_curr):
    """Строгая проверка всех входных параметров перед конвертацией."""
    # 1. Валидация суммы
    if not amount_str or amount_str.strip() == "":
        raise ValueError("Сумма не может быть пустой.")
    
    # Заменяем запятую на точку для поддержки разных форматов ввода
    amount_str = amount_str.strip().replace(',', '.')
    
    try:
        amount = float(amount_str)
    except ValueError:
        raise ValueError("Сумма должна быть корректным числом (например: 100 или 50.5).")
        
    if amount <= 0:
        raise ValueError("Сумма должна быть строго больше нуля.")

    # 2. Валидация кодов валют (Регулярное выражение: ровно 3 латинские буквы)
    # r (raw string), 
    # ^ (карет) — начинаем с начала строки, 
    # [A-Z] — разрешает использовать только заглавные латинские буквы от A до Z,
    # {3} — длина 3 символа,
    # $ (знак доллара) — означает конец строки
    currency_pattern = re.compile(r"^[A-Z]{3}$")
    
    from_curr = from_curr.strip().upper()
    to_curr = to_curr.strip().upper()
    
    if not currency_pattern.match(from_curr):
        raise ValueError(f"Некорректный формат исходной валюты '{from_curr}'. Код должен состоять из 3 букв (например, USD).")
        
    if not currency_pattern.match(to_curr):
        raise ValueError(f"Некорректный формат целевой валюты '{to_curr}'. Код должен состоять из 3 букв (например, RUB).")
        
    if from_curr == to_curr:
        raise ValueError("Исходная и целевая валюты не должны совпадать.")

    return amount, from_curr, to_curr

def get_rates(base_currency='USD'):
    """Получает курсы валют через API с поддержкой резервных серверов и кэшированием."""

    # Get data from log and return
    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, 'r') as f:
            cache = json.load(f)
            cache_time = datetime.fromisoformat(cache['timestamp'])
            if datetime.now() - cache_time < timedelta(hours=CACHE_TTL_HOURS):
                return cache['rates']

    # If log error, get data from online server
    headers = {"User-Agent": "Mozilla/5.0"}
    urls = [
        # no API key 
        #"https://www.cbr-xml-daily.ru/daily_json.js",                      # cbr.ru, это не api, запрос-ответ по другому обрабатывается
        f"https://open.er-api.com/v6/latest/{base_currency}",               # Открытый домен er-api.com
        #f"https://frankfurter.dev/{base_currency}"                          # Официальные данные Европейского Центробанка, надо по другому обрабатывать
    ]

    last_error = ""
    for url in urls:
        try:
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            data = response.json()
            rates = data['rates']
            
            with open(CACHE_FILE, 'w') as f:
                json.dump({'timestamp': datetime.now().isoformat(), 'rates': rates}, f)
            return rates
        except (requests.exceptions.RequestException, ValueError) as e:
            last_error = str(e)
            logging.warning(f"Сервер {url} недоступен или вернул ошибку: {e}")
            continue

    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, 'r') as f:
            return json.load(f)['rates']
            
    raise Exception(f"Все API недоступны и кэш пуст. Ошибка: {last_error}")

def convert_currency(amount_str, from_curr_raw, to_curr_raw):
    """Основная функция конвертации с полной валидацией параметров."""
    try:
        # Валидация типов и форматов данных
        amount, from_curr, to_curr = validate_inputs(amount_str, from_curr_raw, to_curr_raw)
        
        # Получение курсов
        rates = get_rates(from_curr)
        
        # Валидация существования валюты в справочнике API
        if to_curr not in rates:
            raise ValueError(f"Валюта '{to_curr}' не поддерживается международной системой или отсутствует в базе данных API.")
            
        result = amount * rates[to_curr]
        
        logging.info(f"Успешно: {amount} {from_curr} -> {result:.2f} {to_curr}")
        return round(result, 2), from_curr, to_curr
    
    except ValueError as ve:
        logging.error(f"Ошибка валидации: {ve}")
        raise
    except Exception as e:
        logging.error(f"Ошибка во время выполнения операции: {e}")
        raise
