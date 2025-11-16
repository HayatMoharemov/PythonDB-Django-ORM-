from datetime import timedelta, date

from django.core.exceptions import ValidationError
from django.db import models
from .fields import BooleanChoiceField

class Animal(models.Model):
    name = models.CharField(max_length=100)
    species = models.CharField(max_length=100)
    birth_date = models.DateField()
    sound = models.CharField(max_length=100)

    @property
    def age(self):
        age = date.today() - self.birth_date
        return age.days // 365

class Mammal(Animal):
    fur_color = models.CharField(max_length=50)

class Bird(Animal):
    wing_span = models.DecimalField(max_digits=5, decimal_places=2)

class Reptile(Animal):
    scale_type = models.CharField(max_length=50)

class Employee(models.Model):

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    phone_number = models.CharField(max_length=10)

    class Meta:
        abstract = True

class ZooKeeper(Employee):

    class Specialties(models.TextChoices):
        MAMMALS = "Mammals", "Mammals"
        BIRDS = "Birds", "Birds"
        REPTILES = "Reptiles", "Reptiles"
        OTHERS = "Others", "Others"

    specialty = models.CharField(max_length=10,
                                 choices=Specialties.choices)
    managed_animals = models.ManyToManyField(Animal)

    def clean(self, *args, **kwargs):

        if self.specialty not in ZooKeeper.Specialties:
            raise ValidationError('Specialty must be a valid choice.')
        super().save(*args, **kwargs)

class Veterinarian(Employee):
    license_number = models.CharField(max_length=10)
    availability = BooleanChoiceField()
class ZooDisplayAnimal(Animal):

    class Meta:
        proxy = True

    def display_info(self):
        return (f"Meet {self.name}! "
                f"Species: {self.species}, "
                f"born {self.birth_date}. "
                f"It makes a noise like '{self.sound}'.")

    def is_endangered(self):
        endangered_species = ["Cross River Gorilla", "Orangutan", "Green Turtle"]

        if self.species in endangered_species:
            return f"{self.species} is at risk!"
        return f"{self.species} is not at risk."











