import os
import django
from django.db.models import Q, Count, F

# Set up Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "orm_skeleton.settings")
django.setup()

from main_app.models import Profile, Order, Product

def populate_db():

    p1 = Profile.objects.create(
        full_name="Pesho Peshov",
        email="pesho_peshov@peshomail.com",
        phone_number="123456789",
        address="Tsarigradsko Shose 66",
        is_active=True,
    )

    p2 = Profile.objects.create(
        full_name="Sashka Sasheva",
        email="sashka_sasheva@sashemail.com",
        phone_number="987654321",
        address="bul. Hristo Botev 40",
        is_active=True,
    )

    pr1 = Product.objects.create(
        name="Pileshki hapki",
        description="Mnogo vkusni pileshki hapki",
        price=7.89,
        in_stock=10,
        is_available=True,
    )

    pr2 = Product.objects.create(
        name="Margarin",
        description="Mnogo vkusen margarin",
        price=1.59,
        in_stock=8,
        is_available=True,
    )

    order1 = Order.objects.create(
        profile=p1,
        total_price=7.89 + 1.59,
        is_completed=False,
    )
    order1.products.add(pr1, pr2)

    order2 = Order.objects.create(
        profile=p2,
        total_price=1.59,
        is_completed=True,
    )
    order2.products.add(pr2)


def get_profiles(search_string=None) -> str:

    queryset = Profile.objects.all()

    if search_string:
        queryset = queryset.filter(Q(full_name__icontains=search_string) |
                                   Q(email__icontains=search_string) |
                                   Q(phone_number__icontains=search_string))

    queryset = queryset.annotate(num_of_orders=Count('order')).order_by('full_name')

    if not queryset.exists():
        return ""
    result = []
    for profile in queryset:
        result.append(f"Profile: {profile.full_name},"
                      f" email: {profile.email},"
                      f" phone number: {profile.phone_number},"
                      f" orders: {profile.num_of_orders}")

    return '\n'.join(result)

def get_loyal_profiles() -> str:
    queryset = Profile.objects.get_regular_customers()

    if not queryset.exists():
        return ""
    result = []
    for profile in queryset:
        result.append(f"Profile: {profile.full_name}, orders: {profile.num_of_orders}")

    return '\n'.join(result)

def get_last_sold_products() -> str:
    queryset_last_order = Order.objects.order_by('-creation_date').first()

    products = queryset_last_order.products.all()
    if not products.exists():
        return ""

    result = ['Last sold products: ']

    for order in products:
        result.append(order.product.name)

    return ', '.join(result)


def get_top_products() -> str:

    product_qs = Product.objects.annotate(
        sales_count=Count('order_set')
    ).filter(sales_count__gt=0)


    product_qs = product_qs.order_by('-sales_count','name')[:5]

    if not product_qs.exists():
        return ""

    result = ["Top products:"]

    for p in product_qs:
        result.append(f"{p.name}, sold {p.sales_count} times")

    return '\n'.join(result)

def apply_discount():

    orders_qs = (Order.objects
                   .annotate(product_count=Count('products')
                             ).filter(product_count__gt=2, is_completed=False)
                   )
    discount = 0.9

    if not orders_qs.exists():
        return "Discount applied to 0 orders."

    orders_qs.update(total_price=F('total_price') * discount)
    return f"Discount applied to {orders_qs.count()} orders."

def complete_order():

    first_order = (Order.objects
                   .filter(is_completed=False)
                   .order_by('creation_date')
                   .first())

    if not first_order:
        return ""

    first_order.is_completed = True
    first_order.save()

    for p in first_order.products.all():

        if p.in_stock > 0:
            p.in_stock -= 1

            if p.in_stock == 0:
                p.is_available = False

            p.save()

    return 'Order has been completed!'


