"""# Cinema Project

#Опис проекту
Цей Django-проект працює з базою даних PostgreSQL і дозволяє зберігати інформацію про фільми, жанри, режисерів та відгуки користувачів.  
Моделі: Genre, Director, Movie, Review.

 Встановлення та запуск
Клонувати репозиторій:

git clone <URL_репозиторію>
cd cinema_project

Створити віртуальне середовище:
python -m venv venv

 Linux / Mac
source venv/bin/activate

 Windows
venv\Scripts\activate

Встановити залежності:
pip install -r requirements.txt
Налаштувати .env файл у корені проекту (не завантажувати на GitHub):
SECRET_KEY=django-insecure-xxxxx
DB_NAME=cinema_db
DB_USER=postgres
DB_PASSWORD=твій_пароль
DB_HOST=localhost
DB_PORT=5432

Пройти міграції:
python manage.py migrate

Запуск сервера:
python manage.py runserver

Версії
Python: 3.11
Django: 5.2.12

PostgreSQL: 15 (приклад)
Моделі
Genre – жанри фільмів
Поля: name
Director – режисери
Поля: name, birth_date
Movie – фільми
Поля: title, release_date, director (ForeignKey), genre (ForeignKey)
Review – відгуки
Поля: movie (ForeignKey), text, rating, created_at
"""