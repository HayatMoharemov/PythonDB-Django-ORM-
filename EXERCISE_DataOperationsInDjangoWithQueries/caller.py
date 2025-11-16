import os
from typing import Optional

import django
from django.db.models import Case, When, F, Value

# Set up Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "orm_skeleton.settings")
django.setup()

from main_app.models import Pet, Artifact, Location, Car, Task, HotelRoom, Character


def create_pet(name: str, species: str):
    Pet.objects.create(name=name, species=species)
    return f"{name} is a very cute {species}!"


def create_artifact(name: str,
                    origin: str,
                    age: int,
                    description: str,
                    is_magical: bool):
    artifact = Artifact.objects.create(
        name=name,
        origin=origin,
        age=age,
        description=description,
        is_magical=is_magical
    )

    return f"The artifact {name} is {age} years old!"

def rename_artifact(artifact: Artifact, new_name: str):
    artifact.objects.filter(is_magical=True, age__gt=250).update(name=new_name)

def delete_all_artifacts():
    Artifact.objects.all().delete()

def show_all_locations():
    location = Location.objects.all().order_by('-id')
    result = []

    for l in location:
        result.append(f"{l.name} has a population of {l.population}!")

    return '\n'.join(result)

def new_capital():
    first = Location.objects.first()
    if first:
        Location.objects.update(is_capital=False)
        first.is_capital = True
        first.save()

def get_capital():
    return Location.objects.filter(is_capital=True).only('name')

def delete_first_location():
    Location.objects.first().delete()

def apply_discount():
    cars = Car.objects.all()
    for c in cars:
        discount = sum(int(n) for n in str(c.year))
        c.price_with_discount = c.price * (1 - discount / 100)
        c.save()

def get_recent_cars():
    return Car.objects.filter(year__gte=2020).values('model', 'price_with_discount')

def delete_last_car():
    Car.objects.last().delete()

def show_unfinished_tasks():
    tasks = Task.objects.filter(is_finished=False)
    return '\n'.join(f"Task - {t.title} needs to be done until {t.due_date}!"
        for t in tasks)

def complete_odd_tasks():
    tasks = Task.objects.all()
    completed_tasks = []
    for t in tasks:
        if t.id % 2 != 0:
            completed_tasks.append(t)
    Task.objects.bulk_update(completed_tasks, ['is_finished'])

def encode_and_replace(text: str, task_title: str):
    task = Task.objects.all()

    #option 1 python loop:
    # for ch in text:
    #     encoded_text += chr(ord(ch) - 3)

    # for t in task:
    #     if t.title == task_title:
    #         t.description = encoded_text
    #         t.save()

    #Option 2: BEST OPT!!!
    encoded_text = ''.join(chr(ord(ch) - 3) for ch in text)
    Task.objects.filter(title=task_title).update(description=encoded_text)

def get_deluxe_rooms():
    rooms = HotelRoom.objects.filter(room_type=HotelRoom.Choices.DELUXE)
    even_id_rooms = [r for r in rooms if r.id % 2 == 0]

    return '\n'.join(
        f"Deluxe room with number {r.room_number} costs {r.price_per_night}$ per night" for r in even_id_rooms
    )

def increase_room_capacity():
    reserved_rooms = HotelRoom.objects.filter(is_reserved=True).order_by('id')
    previous_room: Optional[HotelRoom] = None

    for r in reserved_rooms:
        if previous_room:
            r.capacity += previous_room.capacity
        else:
            r.capacity += r.id

        previous_room = r
        r.save()

def reserve_first_room():
    first_room = HotelRoom.objects.first()
    first_room.is_reserved = True
    first_room.save()

def delete_last_room():
    last_room = HotelRoom.objects.last()

    if not last_room.is_reserved:
        last_room.delete()

def update_characters():
    Character.objects.update(
        level=Case(
            When(class_name='Mage', then=F('level') + 3),
            default=F('level')
        ),
        intelligence=Case(
            When(class_name='Mage', then=F('intelligence') - 7),
            default=F('intelligence')
        ),
        hit_points=Case(
            When(class_name='Warrior', then=F('hit_points') / 2),
            default=F('hit_points')
        ),
        dexterity=Case(
            When(class_name='Warrior', then=F('dexterity') + 4),
            default=F('dexterity')
        ),
        inventory=Case(
            When(class_name__in=['Assassin', 'Scout'], then=Value('The inventory is empty')),
            default=F('inventory')
        )
    )

def fuse_characters(first_character: Character, second_character: Character):
    inventory = None

    if first_character.class_name in [Character.Choices.MAGE, Character.Choices.SCOUT]:
        inventory = "Bow of the Elven Lords, Amulet of Eternal Wisdom"
    elif first_character.class_name in [Character.Choices.WARRIOR, Character.Choices.ASSASSIN]:
        inventory = "Dragon Scale Armor, Excalibur"
    Character.objects.create(
        name=(first_character.name + ' ' + second_character.name),
        class_name = Character.Choices.FUSION,
        level = (first_character.level + second_character.level) // 2,
        strength = (first_character.strength + second_character.strength) * 1.2,
        dexterity = (first_character.dexterity + second_character.dexterity) * 1.4,
        intelligence = (first_character.intelligence + second_character.intelligence) * 1.5,
        hit_points = (first_character.hit_points + second_character.hit_points) * 1.5,
        inventory = inventory
    )

    first_character.delete()
    second_character.delete()


def grand_dexterity():
    Character.objects.all().update(dexterity=30)

def grand_intelligence():
    Character.objects.all().update(intelligence=40)

def grand_strength():
    Character.objects.all().update(strength=30)

def delete_characters():
    Character.objects.filter(inventory='The inventory is empty').delete()