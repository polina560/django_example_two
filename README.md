# Django Backend Template

Шаблон для быстрого старта разработки бэкенд-приложений на **Django**.

---

## 📦 Требования

Для запуска проекта необходимо установить:

- **Python** и **pip**
- **MySQL** или **PostgreSQL**

---

## ⚙️ Настройка виртуальной среды 

Для создания и активации виртуальной среды выполните следующие шаги:

1. Для создания виртуальной среды нужно выполнить следующую команду `python -m venv .venv`.
2. Для дальнейшего использования нужно активировать виртуальную среду с помощью `activate.bat`, находящегося в `.venv/Scripts/ ` на Windows или в `.venv/bin` на Linux.
   При работе с PowerShell необходимо установить разрешения на исполнение скриптов для текущего пользователя `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`,
   после чего выполнить `.venv\Scripts\Activate.ps1`

---

## 🚀 Установка и запуск проекта

### 1. Клонирование репозитория

```shell
git clone [URL репозитория]
cd [название-папки-проекта]
```

### 2. Установка зависимостей PHP

```shell
python -m pip install Django psycopg2 djangorestframework django-unfold python-dotenv pillow
```

### 3. Установка зависимостей JavaScript

```shell
```

### 4. Настройка окружения

[//]: # (- Настройте параметры базы данных в `.env`)
- Настройте параметры базы данных в `settings.py`

- В postgreSQL создайте БД с нужным названием:
```shell
CREATE DATABASE example;
```

### 5. Запуск миграций базы данных

```shell
 python manage.py migrate
```

### 6. Создание администратора Moonshine

```shell
python manage.py createsuperuser
```

## 🖥 Локальный запуск

1. Запуск Django-сервера:
   ```bash
   python manage.py runserver    
   ```



Django Admin Panel будет доступна по адресу:  
[http://127.0.0.1:8000/](http://localhost:8000/admin)


---
