# neyron-company-test
Тестовое задание для компании Нейрон

# Запуск

```bash
python3.9 -m venv venv
```

```bash
. venv/bin/activate
```

```bash
pip3 install -r requirements.txt
```

Если надо, то можно запустить постгрес командой

```bash
docker compose -f docker/docker-compose.yml up -d --build
```

Скопировать example.env в .env - в целом можно заполнить только секрет, остальное можно оставить как есть.

```bash
gunicorn src.app:assemble_app --bind localhost:8080 --worker-class aiohttp.GunicornWebWorker
```

1) Сделать запрос на POST http://localhost:8080 с картинкой в теле и токенов аутентификации

Можно использовать work_with_jwt.py для генерации валидного токена с рандомным гуидом клиента. Если прислать свой гуид через --guid, то он будет забит в sub

```bash
python3 work_with_jwt.py

python3 work_with_jwt.py --guid 6476f3cc-ea8f-4737-bd01-9f528939dbcf
```

2) Сделать запрос на GET http://localhost:8080/id, где id - вернувшийся в ответе id из запроса выше. Не забываем про токен. Будут ошибки, если токен имеет гуид не владельца картинки

3) Сделать запрос на GET http://localhost:8080/logs, чтобы получить все логи из файла, при каждом запросе по одному логу сохраняется, в том числе ошибки