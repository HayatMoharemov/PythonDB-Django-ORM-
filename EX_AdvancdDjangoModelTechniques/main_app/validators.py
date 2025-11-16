import re
from django.core.exceptions import ValidationError


def validate_name(value:str) -> None:
    for char in value:
        if not (char.isalpha() or char.isspace()):
            raise ValidationError("Name can only contain letters and spaces")

def validate_age(value:int) -> None:
    if value < 18:
        raise ValidationError("Age must be greater than or equal to 18")

def phone_validator(value:str) -> None:
    if not re.match(r'^\+359\d{9}$', value):
        raise ValidationError("Phone number must start with '+359' followed by 9 digits")