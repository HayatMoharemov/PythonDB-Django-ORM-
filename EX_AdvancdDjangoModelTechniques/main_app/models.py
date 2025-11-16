from decimal import Decimal
from itertools import product

from django.contrib.messages.context_processors import messages
from django.contrib.postgres.search import SearchVectorField
from django.core.validators import URLValidator, EmailValidator, MinValueValidator, MinLengthValidator
from django.db import models

from .mixins import RechargeEnergyMixin
from .validators import *


class Customer(models.Model):

    name = models.CharField(max_length=100, validators=[validate_name])
    age = models.PositiveIntegerField(validators=[MinValueValidator(
        limit_value=18,
        message="Age must be greater than or equal to 18"
    )])
    email = models.EmailField(error_messages={"invalid": "Enter a valid email address"})
    phone_number = models.CharField(max_length=13,validators=[phone_validator])
    website_url = models.URLField(
    error_messages={"invalid": "Enter a valid URL"}
)

class BaseMedia(models.Model):
    class Meta:
        abstract = True
        ordering =['-created_at', 'title']

    title = models.CharField(max_length=100)
    description = models.TextField()
    genre = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

class Book(BaseMedia):
    author = models.CharField(
        max_length=100,
        validators=[MinLengthValidator(
            5, message='Author must be at least 5 characters long'
        )]),
    isbn = models.CharField(max_length=20,
                            validators=[MinLengthValidator(
                                6,
                                message='ISBN must be at least 5 characters long'
                            )])

    class Meta(BaseMedia.Meta):
        verbose_name = 'Model Book'
        verbose_name_plural = 'Models of type - Book'

class Movie(BaseMedia):
    director = models.CharField(max_length=100,
                                validators=[MinLengthValidator(
                                    8,
                                    message='Director must be at least 8 characters long'
                                )])

    class Meta(BaseMedia.Meta):
        verbose_name = 'Model Movie'
        verbose_name_plural = 'Models of type - Movie'

class Music(BaseMedia):
    artist = models.CharField(max_length=100,
                              validators=[MinLengthValidator(
                                  9,
                                  message='Artist must be at least 9 characters long'
                              )])

    class Meta(BaseMedia.Meta):
        verbose_name = 'Model Music'
        verbose_name_plural = 'Models of type - Music'

class Product(models.Model):
    TAX_PERCENT: Decimal = Decimal('0.08')
    SHIPPING_MULTIPLIER: Decimal = Decimal('2.00')
    TYPE_PRODUCT: str = 'Product'

    name = models.CharField(
        max_length=100
    )
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def calculate_tax(self):
        return self.price * self.TAX_PERCENT

    def calculate_shipping(self, weight: Decimal):
        return weight * self.SHIPPING_MULTIPLIER

    def format_product_name(self):
        return f"{self.TYPE_PRODUCT}: {self.name}"

class DiscountedProduct(Product):

    class Meta:
        proxy = True

    TAX_PERCENT: Decimal = Decimal('0.05')
    SHIPPING_MULTIPLIER: Decimal = Decimal('1.50')
    TYPE_PRODUCT: str = 'Discounted Product'

class Hero(models.Model, RechargeEnergyMixin):
    ABILITY_ENERGY_CONSUMPTION: int = 0

    name = models.CharField(max_length=100)
    hero_title = models.CharField(max_length=100)
    energy = models.PositiveIntegerField()

    @property
    def required_energy_message(self):
        return ""

    @property
    def successful_ability_usage_message(self):
        return ""

    def use_ability(self) -> str:
        if self.energy < self.ABILITY_ENERGY_CONSUMPTION:
            return self.required_energy_message
        self.energy = max(self.energy - self.ABILITY_ENERGY_CONSUMPTION,1)
        return self.successful_ability_usage_message

class SpiderHero(Hero):
    ABILITY_ENERGY_CONSUMPTION = 80
    class Meta:
        proxy = True


    def swing_from_buildings(self) -> str:
        return self.use_ability()

    @property
    def required_energy_message(self):
        return f"{self.name} as Spider Hero is out of web shooter fluid"


    @property
    def successful_ability_usage_message(self):
        return f"{self.name} as Spider Hero swings from buildings using web shooters"
class FlashHero(Hero):
    ABILITY_ENERGY_CONSUMPTION = 65

    class Meta:
        proxy = True

    def run_at_super_speed(self):
        return self.use_ability()

    @property
    def required_energy_message(self):
        return f"{self.name} as Flash Hero needs to recharge the speed force"


    @property
    def successful_ability_usage_message(self):
        return f"{self.name} as Flash Hero runs at lightning speed, saving the day"


class Document(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    search_vector = SearchVectorField(null=True,
                                      db_index=True,)

    class Meta:
        indexes = ['search_vector']