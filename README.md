# Yatube API

API для социальной сети Yatube. Финальный проект спринта.

## Описание

API позволяет:
- Создавать, читать и редактировать посты.
- Создавать и читать комментарии к постам.
- Просматривать группы и создавать посты в них.
- Подписываться на пользователей и просматривать свои подписки.

## Технологии

- Python 3.12+
- Django 5.1.1
- Django REST Framework 3.15
- JWT аутентификация (SimpleJWT)
- Pillow
- SQLite3 (по умолчанию)

## Установка и запуск

### Windows (PowerShell)

1. Перейдите в папку проекта:
    ```powershell
    cd yatube_api
    ```

2. Активируйте виртуальное окружение:
    ```powershell
    .\venv\Scripts\Activate.ps1
    ```
    *(Если появится предупреждение про выполнение скриптов, введите `A` и нажмите Enter)*

3. Установите зависимости:
    ```powershell
    pip install -r requirements.txt
    ```

4. Примените миграции:
    ```powershell
    python manage.py migrate
    ```

5. Создайте суперпользователя:
    ```powershell
    python manage.py createsuperuser
    ```

6. Запустите сервер:
    ```powershell
    python manage.py runserver
    ```

## Тестирование

```bash
python manage.py test
```

## Аутентификация

Проект использует JWT-токены для аутентификации.

### Получение токена

```bash
POST /api/v1/jwt/create/
{
    "username": "your_username",
    "password": "your_password"
}
```

### Ответ

```json
{
    "refresh": "eyJhbGciOiJIUzI1NiIs...",
    "access": "eyJhbGciOiJIUzI1NiIs..."
}
```

### Обновление токена

```bash
POST /api/v1/jwt/refresh/
{
    "refresh": "<refresh_token>"
}
```

### Проверка токена

```bash
POST /api/v1/jwt/verify/
{
    "token": "<access_token>"
}
```

### Использование токена

Токен передается в заголовке каждого запроса:

```
Authorization: Bearer <access_token>
```

## API Эндпоинты

### Посты

| Метод | URL | Описание |
|-------|-----|----------|
| GET | `/api/v1/posts/` | Список постов |
| POST | `/api/v1/posts/` | Создать пост |
| GET | `/api/v1/posts/{id}/` | Получить пост |
| PUT/PATCH | `/api/v1/posts/{id}/` | Редактировать пост |
| DELETE | `/api/v1/posts/{id}/` | Удалить пост |

### Группы

| Метод | URL | Описание |
|-------|-----|----------|
| GET | `/api/v1/groups/` | Список групп |
| GET | `/api/v1/groups/{id}/` | Получить группу |

### Комментарии

| Метод | URL | Описание |
|-------|-----|----------|
| GET | `/api/v1/posts/{post_id}/comments/` | Список комментариев |
| POST | `/api/v1/posts/{post_id}/comments/` | Создать комментарий |
| GET | `/api/v1/posts/{post_id}/comments/{id}/` | Получить комментарий |
| PUT/PATCH | `/api/v1/posts/{post_id}/comments/{id}/` | Редактировать комментарий |
| DELETE | `/api/v1/posts/{post_id}/comments/{id}/` | Удалить комментарий |

### Подписки

| Метод | URL | Описание |
|-------|-----|----------|
| GET | `/api/v1/follow/` | Список подписок текущего пользователя |
| POST | `/api/v1/follow/` | Подписаться на пользователя |

## Документация

После запуска сервера документация доступна по адресу:
```
http://localhost:8000/redoc/
```