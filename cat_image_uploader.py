import requests
import json
from tqdm import tqdm
import time
import urllib.parse

text = input('Введите текст к картинке: ')
yd_token = input('Введите токен Яндекс.Диска: ')

# Кодируем текст для URL
encoded_text = urllib.parse.quote(text)

# Инициализация прогресс-бара
pbar = tqdm(total=4, desc="Общий прогресс", unit="шаг")

# Создаем папку на яндекс диске
pbar.set_description("Создание папки на Яндекс.Диске")
params = {'path': 'FPY-140'}
headers = {'Authorization': f'OAuth {yd_token}'}
response = requests.put('https://cloud-api.yandex.net/v1/disk/resources',
                        headers=headers, params=params)
pbar.update(1)
time.sleep(0.5)

# Загрузка картинки на яндекс диск
pbar.set_description("Загрузка картинки на Яндекс.Диск")
params = {
    'path': f'FPY-140/{text}.jpg',  # Здесь оригинальный текст для имени файла
    'url': f'https://cataas.com/cat/says/{encoded_text}'
    # Здесь закодированный текст для URL
}
response = requests.post(
    'https://cloud-api.yandex.net/v1/disk/resources/upload',
    headers=headers, params=params)
pbar.update(1)
time.sleep(0.5)

# Получение информации о загруженном файле
pbar.set_description("Получение информации о файле")
params = {
    'path': f'FPY-140/{text}.jpg',
}
response = requests.get('https://cloud-api.yandex.net/v1/disk/resources',
                        headers=headers, params=params)
pbar.update(1)
time.sleep(0.5)

# Сохранение информации в json-файл
pbar.set_description("Сохранение информации в JSON")
data = response.json()
info = {
    "Имя файла": data['name'],
    "Размер файла": f"{data['size']} байт"
}

# Используем безопасное имя для JSON файла
import re

safe_filename = re.sub(r'[<>:"/\\|?*]', '_', text)

with open(f'{safe_filename}.json', mode='w', encoding='utf-8') as f:
    json.dump(info, f, ensure_ascii=False, indent=2)
pbar.update(1)
time.sleep(0.5)

pbar.close()