# Yatube API

Финальный проект спринта: API для социальной сети Yatube.

## Описание

API позволяет:
*   Создавать, читать и редактировать посты.
*   Создавать и читать комментарии к постам.
*   Просматривать группы и создавать посты в них.
*   Подписываться на пользователей и просматривать свои подписки.

## Технологии

*   Python 3.12+
*   Django 5.1.1
*   Django REST Framework
*   Pillow

## Установка и запуск (для Windows / PowerShell)

1.  Перейдите в папку проекта:
    ```powershell
    cd yatube_api
    ```
2.  Активируйте виртуальное окружение (команда специально для PowerShell):
    ```powershell
    .\env\Scripts\Activate.ps1
    ```
    *(Если появится предупреждение про выполнение скриптов, просто введите `A` и нажмите Enter)*.
3.  Установите зависимости:
    ```powershell
    pip install -r requirements.txt
    ```
4.  Примените миграции:
    ```powershell
    python manage.py migrate
    ```
5.  Создайте суперпользователя (для входа в админку и API):
    ```powershell
    python manage.py createsuperuser
    ```
6.  Запустите сервер:
    ```powershell
    python manage.py runserver