# Skystore

Интернет-магазин на Django для продажи плагинов и примеров кода.
Проект дорабатывается на каждом уроке курса.

## Возможности

- Главная страница с каталогом товаров из базы данных
- Страница контактов с формой обратной связи и контактными данными из БД
- Модели категорий и продуктов, связанные через ForeignKey
- Админка для управления категориями, продуктами и контактами
- Фикстуры и кастомная команда для наполнения базы тестовыми данными

## Стек

- Python
- Django 5.2
- PostgreSQL
- Bootstrap 5

## Установка

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Настройка базы данных

Создайте базу данных PostgreSQL, затем скопируйте `.env.sample` в `.env`
и укажите свои параметры подключения:

```
DB_ENGINE=django.db.backends.postgresql
DB_NAME=skystore
DB_USER=postgres
DB_PASSWORD=ваш_пароль
DB_HOST=localhost
DB_PORT=5432
```

## Запуск

```
python manage.py migrate
python manage.py fill
python manage.py createsuperuser
python manage.py runserver
```

Приложение доступно по адресу http://127.0.0.1:8000/

## Маршруты

- `/` — главная страница (каталог)
- `/contacts/` — страница контактов
- `/admin/` — административная панель

## Наполнение базы

Команда `python manage.py fill` удаляет существующие данные и загружает
категории и продукты из фикстур `catalog/fixtures/`.
"" 
"* Pull Request ��� �஢�ન ����譥�� ������� 23" 
"" 
"* Pull Request ��� �஢�ન ����譥�� ������� 23" 
