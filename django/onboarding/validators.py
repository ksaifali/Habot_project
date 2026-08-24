import re
from datetime import date

from rest_framework import serializers

NAME_PATTERN = re.compile(r"^[A-Za-z]+(?:[ '-][A-Za-z]+)*$")
PHONE_PATTERN = re.compile(r"^\+[1-9][0-9]{7,14}$")


def validate_person_name(value: str) -> str:
    normalized = " ".join(value.strip().split())
    if not NAME_PATTERN.fullmatch(normalized):
        raise serializers.ValidationError("Use letters separated only by single spaces, apostrophes, or hyphens.")
    return normalized


def validate_e164_phone(value: str) -> str:
    if not PHONE_PATTERN.fullmatch(value):
        raise serializers.ValidationError("Use E.164 format: '+' followed by 8 to 15 digits.")
    return value


def age_on(birth_date: date, reference_date: date) -> int:
    return reference_date.year - birth_date.year - ((reference_date.month, reference_date.day) < (birth_date.month, birth_date.day))


def validate_student_age(value: date) -> date:
    if not 3 <= age_on(value, date.today()) <= 25:
        raise serializers.ValidationError("The student must be between 3 and 25 years old, inclusive.")
    return value
