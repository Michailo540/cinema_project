# queries.py
import django, os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cinema.settings')
django.setup()

from movies.models import Genre, Director, Movie, Review
from django.db.models import Count, Avg, Min, Max, Q, F

#завдання 1
# Отримати всі фільми (повні об'єкти)
movies = Movie.objects.all()
print("Всі фільми:")
print(movies)


# Тільки назви — flat=True повертає список рядків, не кортежів
titles = Movie.objects.values_list("title", flat=True)
print("Список назв:")
print(list(titles))


# Завдання 2 — Фільтрація за рейтингом

top_movies = Movie.objects.filter(rating__gte=8.5).order_by("-rating")

print("Фільми з рейтингом >= 8.5:")
for m in top_movies:
    print(m.title, m.rating)

# Завдання 3 — Пошук з Q
# Фільми, де в назві є "Blade" АБО "Dark"
result = Movie.objects.filter(
    Q(title__icontains="Blade") | Q(title__icontains="Dark")
)

print("\nBlade або Dark:")
for m in result:
    print(m.title)

# Завдання 4 — Фільмографія Нолана

nolan_films = Movie.objects.filter(director__last_name="Nolan")
print("\nФільми Нолана:")
for m in nolan_films:
    print(m.title)


# Завдання 5 — Sci-Fi після 2015

scifi_movies = Movie.objects.filter(
    genre__name="Sci-Fi",
    year__gt=2015
).order_by("year")

print("\nSci-Fi після 2015:")
for m in scifi_movies:
    print(m.title, m.year)


# Завдання 6 — exclude()


# Фільми НЕ Drama і НЕ Comedy
result = Movie.objects.exclude(
    Q(genre__name="Drama") | Q(genre__name="Comedy")
)

print("\nНе Drama і не Comedy:")
for m in result:
    print(m.title, "—", m.genre.name if m.genre else "без жанру")

# Завдання 7 — Пагінація


by_rating = Movie.objects.order_by("-rating")

page1 = by_rating[:4]
page2 = by_rating[4:8]

print("\nСторінка 1:")
for m in page1:
    print(m.title, m.rating)

print("\nСторінка 2:")
for m in page2:
    print(m.title, m.rating)


# Завдання 8 — Кількість фільмів у жанрах

genres = Genre.objects.annotate(
    movie_count=Count("movie")
).order_by("-movie_count")

print("\nКількість фільмів по жанрах:")
for g in genres:
    print(g.name, ":", g.movie_count)


# Завдання 9 — Середній рейтинг

total_avg = Movie.objects.aggregate(avg=Avg("rating"))
print("\nСередній рейтинг:", total_avg["avg"])

directors = Director.objects.annotate(
    avg_rating=Avg("movie__rating")
).values("last_name", "avg_rating").order_by("-avg_rating")

print("\nСередній рейтинг по режисерах:")
for d in directors:
    print(d["last_name"], ":", d["avg_rating"])


# Завдання 10 — Без відгуків

no_reviews = Movie.objects.filter(review__isnull=True)

print("\nФільми без відгуків:")
for m in no_reviews:
    print(m.title)


# Завдання 11 — Масовий update

updated_count = Movie.objects.filter(rating__lt=7.8).update(is_public=False)
print(f"\nОновлено: {updated_count} фільмів")

# Завдання 12 — F()

Movie.objects.filter(
    director__last_name="Tarantino"
).update(rating=F("rating") + 0.2)

print("\nРейтинг Тарантіно оновлено")


# Завдання 13 — Відгуки Inception
try:
    inception = Movie.objects.get(title="Inception")

    reviews = inception.review_set.all()
    print("\nВідгуки Inception:")
    for r in reviews:
        print(r.score, ":", r.text)

    avg_score = inception.review_set.aggregate(avg=Avg("score"))
    print("Середня оцінка:", avg_score["avg"])

except Movie.DoesNotExist:
    print("\nInception не знайдено")


# Завдання 14 — Найкращий режисер


best_director = Director.objects.annotate(
    avg=Avg("movie__rating")
).order_by("-avg").first()

print("\nНайкращий режисер:")
print(best_director.last_name, best_director.avg)


# Завдання 15 — Власний запит


longest_movies = Movie.objects.order_by("-duration")[:3]

print("\nТоп 3 найдовших фільми:")
for m in longest_movies:
    print(m.title, m.duration)