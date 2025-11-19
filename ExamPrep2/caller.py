import os
import django
from django.db.models import Count, F, Q, Value
from django.db.models.functions import Least

# Set up Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "orm_skeleton.settings")
django.setup()

from main_app.models import Director, Actor, Movie


def populate_db():

    d1 = Director.objects.create(
        full_name="Christopher Nolan",
        birth_date="1970-07-30",
        nationality="British-American",
        years_of_experience=25
    )

    d2 = Director.objects.create(
        full_name="Sofia Coppola",
        birth_date="1971-05-14",
        nationality="American",
        years_of_experience=18
    )


    a1 = Actor.objects.create(
        full_name="Leonardo DiCaprio",
        birth_date="1974-11-11",
        nationality="American",
        is_awarded=True
    )

    a2 = Actor.objects.create(
        full_name="Scarlett Johansson",
        birth_date="1984-11-22",
        nationality="American",
        is_awarded=False
    )

    a3 = Actor.objects.create(
        full_name="Christian Bale",
        birth_date="1974-01-30",
        nationality="British",
        is_awarded=True
    )


    m1 = Movie.objects.create(
        title="Inception",
        release_date='2010-7-16',
        storyline="A thief who steals corporate secrets through dream-sharing technology.",
        genre=Movie.GenreChoices.ACTION,
        rating=8.8,
        is_classic=False,
        is_awarded=True,
        director=d1,
        starring_actor=a1,
    )

    m1.actors.set([a1, a3])

    m2 = Movie.objects.create(
        title="Lost in Translation",
        release_date='2003-9-18',
        storyline="A faded movie star and a neglected young woman form an unlikely bond.",
        genre=Movie.GenreChoices.DRAMA,
        rating=7.7,
        is_classic=True,
        is_awarded=True,
        director=d2,
        starring_actor=a2,
    )

    m2.actors.set([a1, a2])


def get_directors(search_name=None, search_nationality=None):

    directors_match = Director.objects.all()

    if not search_name:
        return ""
    directors_match.filter(full_name__icontains=search_name)

    if not search_nationality:
        return ""
    directors_match.filter(nationality__icontains=search_nationality)

    directors_match = directors_match.order_by('full_name')

    return '\n'.join(f"Director: {d.full_name}, "
                     f"nationality: {d.nationality}, "
                     f"experience: {d.years_of_experience}"
                     for d in directors_match)


def get_top_director():

    top_director = (Director.objects
                    .filter('-movies_count', 'full_name')
                    .first())

    if not top_director:
        return ""

    return '\n'.join(f"Top Director: {d.full_name},"
                     f" movies: {d.movies_count}."
                     for d in top_director)

def get_top_actor():

    top_actor = (Actor.objects
                 .annotate(movies_starred=Count('movie_starring_actor'))
                 .order_by('-movies_starred', 'full_name')
                 .first())

    if not top_actor:
        return ""

    actor_movies = Movie.objects.filter(starring_actor=top_actor)

    return ((f'Top Actor: {top_actor.full_name}, '
            f'starring in movies: ') +
            ', '.join(f"{a.title}" for a in actor_movies))



def get_actors_by_movies_count():

    top_three_actors = Actor.objects.get_actors_by_movies_count()[:3]

    if not top_three_actors.exists():
        return ""

    return '\n'.join(f"{a.full_name}, "
                         f"participated in {a.actors_movies_count} movies"
                         for a in top_three_actors)

def get_top_rated_awarded_movie():

    highest_rating_movie = (Movie.objects
                            .filter(is_awarded=True)
                            .order_by('-rating','title')
                            .first())

    if not highest_rating_movie:
        return ""


    return (f"Top rated awarded movie: {highest_rating_movie.title},"
            f" rating: {highest_rating_movie.rating}."
            f" Starring actor: {highest_rating_movie.starring_actor.full_name if highest_rating_movie.starring_actor else 'N/A'}."
            f" Cast: " + ", ".join(a.full_name for a in highest_rating_movie.actors.all()))

def increase_rating():

    eligible_movies = Movie.objects.filter(Q(is_classic=True) & Q(rating__lt=10.0))

    if not eligible_movies.exists():
        return "No ratings increased."

    eligible_movies.update(rating=Least(F('rating') + 0.1, Value(10.0)))

    return f"Rating increased for {eligible_movies.count()} movies."