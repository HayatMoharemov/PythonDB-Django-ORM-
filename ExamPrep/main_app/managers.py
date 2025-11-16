from django.db import models
from django.db.models.aggregates import Count


class GetRegularCustomers(models.Manager):

    def get_regular_customers(self):
        return (
            self.annotate(order_count=Count('order'))
                .filter(order_count__gt=2)
                .order_by('-order_count')
        )