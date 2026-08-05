# Yatube API

Финальный проект спринта: API для социальной сети Yatube.

## Описание

API позволяет:
* Создавать, читать и редактировать посты.
* Создавать и читать комментарии к постам.
* Просматривать группы и создавать посты в них.
* Подписываться на пользователей и просматривать свои подписки.

## Технологии

* Python 3.12+
* Django 5.1.1
* Django REST Framework 3.15
* JWT аутентификация (SimpleJWT)
* Pillow
* Djoser (управление пользователями)
* SQLite3 (по умолчанию)

## Установка и запуск (для Windows / PowerShell)

1. Перейдите в папку проекта:
    powershell
    cd yatube_api
2. Активируйте виртуальное окружение:
    powershell
    .\venv\Scripts\Activate.ps1
3. Установите зависимости:

    powershell
    pip install -r requirements.txt
4. Примените миграции:
    powershell
    python manage.py migrate
5. Создайте суперпользователя (для входа в админку и API):
    powershell
    python manage.py createsuperuser
6. Запустите сервер:
    powershell
    python manage.py runserver 
7. Получение токена
    POST /api/v1/jwt/create/
    {
        "username": "your_username",
        "password": "your_password"
    }
8. Обновление токена
    POST /api/v1/jwt/refresh/
    {
        "refresh": "<refresh_token>"
    }
9.  Проверка токена
        POST /api/v1/jwt/verify/
    {
        "token": "<access_token>"
    }
10. После запуска сервера документация доступна по адресу:
     http://localhost:8000/redoc/