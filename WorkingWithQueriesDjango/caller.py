import os
import django




# Set up Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "orm_skeleton.settings")
django.setup()

from main_app.models import Book, Author, Review
from django.db import connection
from pprint import pp

def find_books_by_genre_and_language(genre: str, language: str):
    books = Book.objects.filter(genre=genre, language=language)
    return books

def find_authors_nationalities():
    authors = Author.objects.exclude(nationality=None)
    return '\n'.join(f"{a.first_name} {a.last_name} is {a.nationality}" for a in authors)

def order_books_by_year():
    books = Book.objects.order_by('publication_year', 'title')

    return '\n'.join(f"{b.publication_year} year: {b.title} by {b.author}" for b in books)

def delete_review_by_id(id: int):
    reviews = Review.objects.get(id=id)

    if reviews:
        reviews.delete()
        return f"Review by {reviews.reviewer_name} was deleted"
    return None

def filter_authors_by_nationalities(nationality: str | None):

    filtered_authors = Author.objects.filter(nationality=nationality).order_by('first_name','last_name')


    return '\n'.join(f"{a.biography}" if a.biography
                     else f"{a.first_name} {a.last_name}"
                     for a in filtered_authors)

def filter_authors_by_birth_year(year_1, year_2):
    filtered_authors = Author.objects.filter(
        birth_date__year__gte=year_1,
        birth_date__year__lte=year_2).order_by(
        '-birth_date'
    )

    return '\n'.join(f"{a.birth_date}: {a.first_name} {a.last_name}" for a in filtered_authors)

def change_reviewer_name(name: str, new_name: str):
    reviewer = list(Review.objects.filter(reviewer_name=name))

    if reviewer:
        for r in reviewer:
            r.reviewer_name = new_name

        Review.objects.bulk_update(reviewer,['reviewer_name'])
    return Review.objects.all()