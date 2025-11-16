import os
import django
from django.db.models import Sum, Q, F

# Set up Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "orm_skeleton.settings")
django.setup()

# Import your models
# from django.db import models

from main_app.models import Product, Order, Customer


def product_quantity_ordered():
    total_products_ordered = ((Product.objects.annotate(
        total_ordered_quantity=Sum('orderproduct__quantity'))
                               .exclude(total_ordered_quantity=None))
                              .order_by('-total_ordered_quantity'))

    return '\n'.join(f"Quantity ordered of {p.name}: {p.total_ordered_quantity}" for p in total_products_ordered)


def ordered_products_per_customer():
    prefetched_orders = (Order.objects.prefetch_related(
        'orderproduct_set__product__category').order_by('id'))

    result = []
    for order in prefetched_orders:
        result.append(f"Order ID: {order.id}, Customer: {order.customer.username}")
        for order_product in order.orderproduct_set.all():
            result.append(f"- Product: {order_product.product.name}, Category: {order_product.product.category.name}")

    return "\n".join(result)

def filter_products():
    query= Q(is_available=True) & Q(price__gte=3)

    filtered_products = Product.objects.filter(query).order_by('-price', 'name')

    return '\n'.join(f"{p.name}: {p.price}lv." for p in filtered_products)

def give_discount():
    reduction = F('price') * 0.7
    query = Q(is_available=True) & Q(price__gte=3)

    Product.objects.filter(query).update(price=reduction)

    all_available_products = Product.objects.filter(is_available=True).order_by('-price', 'name')

    return '\n'.join(f"{p.name}: {p.price}lv." for p in all_available_products)