from decimal import Decimal

from django.db import models
from django.db.models import Count, Max, Min, Avg

from main_app.querysets import VideoGameQuerySet


class RealEstateListingManager(models.Manager):

    def by_property_type(self, property_type: str):
        return self.filter(property_type=property_type)

    def in_price_range(self, min_price: Decimal, max_price: Decimal):
        return self.filter(price__gte=min_price, price__lte=max_price)

    def with_bedrooms(self, bedrooms_count: int):
        return self.filter(bedrooms=bedrooms_count)

    def popular_locations(self):
        return self.values('location').annotate(
            location_count=Count('location')
        ).order_by('-location_count', 'location')[:2]



class VideoGameManager(models.Manager.from_queryset(VideoGameQuerySet)):

    def highest_rated_game(self):
        return self.order_by('-rating').firt()

    def lowest_rated_game(self):
        return self.order_by('rating').first()

    def average_rating(self):
        average_rating = self.aggregate(avg_rating=Avg('rating'))['avg_rating']

        return f"{average_rating:.1f}"
