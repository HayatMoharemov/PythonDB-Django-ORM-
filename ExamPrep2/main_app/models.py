from django.core.validators import MaxLengthValidator, MinLengthValidator, MinValueValidator, MaxValueValidator
from django.db import models

from main_app.managers import DirectorManager


class Base(models.Model):

    class Meta:
        abstract = True

    full_name = models.CharField(max_length=120,
                                 validators=[MinLengthValidator(2)])
    birth_date = models.DateField(default='1900-01-01')
    nationality = models.CharField(max_length=50,
                                   default='Unknown')


class Director(Base):
    years_of_experience = models.SmallIntegerField(default=0,
                                                   validators=[MinValueValidator(0)])

    objects = DirectorManager()

class Actor(Base):
    is_awarded = models.BooleanField(default=False)
    last_updated = models.DateTimeField(auto_now=True)

    objects = DirectorManager()

class Movie(models.Model):

    class GenreChoices(models.TextChoices):
        ACTION = 'Action', 'Action'
        COMEDY = 'Comedy', 'Comedy'
        DRAMA = 'Drama', 'Drama'
        OTHER = 'Other', 'Other'

    title = models.CharField(max_length=150,
                             validators=[MinLengthValidator(5)])
    release_date = models.DateField()
    storyline = models.TextField(null=True,
                                 blank=True)
    genre = models.CharField(choices=GenreChoices.choices,
                             max_length=6,
                             default=GenreChoices.OTHER)
    rating = models.DecimalField(max_digits=3,
                                 decimal_places=1,
                                 validators=[MinValueValidator(0.0),
                                             MaxValueValidator(10.0)])
    is_classic = models.BooleanField(default=False)
    is_awarded = models.BooleanField(default=False)
    last_updated = models.DateTimeField(auto_now=True)
    director = models.ForeignKey(Director,
                                 on_delete=models.CASCADE,
                                 related_name='movie_director')
    starring_actor = models.ForeignKey(Actor,
                                       blank=True,
                                       null=True,
                                       on_delete=models.SET_NULL,
                                       related_name='movie_starring_actor')
    actors = models.ManyToManyField(Actor,
                                    related_name='movie_actors')
