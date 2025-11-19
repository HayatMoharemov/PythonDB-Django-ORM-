from django.db import models
from django.db.models import Count


class DirectorManager(models.Manager):

    def get_directors_by_movies_count(self):

        movie_directors_count = self.annotate(
            directors_movies_count=Count('movie_director')
        ).order_by('-directors_movies_count', 'full_name')

        return movie_directors_count

    def get_actors_by_movies_count(self):
        actors_movies_count = self.annotate(
            actors_movies_count=Count('movie_starring_actor')
        ).order_by('-actors_movies_count', 'full_name')

        return actors_movies_count