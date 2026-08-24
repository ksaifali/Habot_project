from collections.abc import Mapping

from rest_framework import serializers

from .dcyn import evaluate_dcyn
from .models import StudentOnboarding
from .strict import RejectUnknownFieldsMixin
from .validators import validate_e164_phone, validate_person_name, validate_student_age


class StrictBooleanField(serializers.BooleanField):
    def to_internal_value(self, data):
        if type(data) is not bool:
            self.fail("invalid", input=data)
        return data


class StudentOnboardingSerializer(RejectUnknownFieldsMixin, serializers.ModelSerializer):
    external_reference = serializers.RegexField(regex=r"^[A-Z0-9][A-Z0-9-]{5,35}$", min_length=6, max_length=36)
    first_name = serializers.CharField(min_length=1, max_length=50, validators=[validate_person_name])
    last_name = serializers.CharField(min_length=1, max_length=50, validators=[validate_person_name])
    date_of_birth = serializers.DateField(validators=[validate_student_age])
    parent_or_guardian_name = serializers.CharField(min_length=2, max_length=100, validators=[validate_person_name])
    parent_or_guardian_email = serializers.EmailField(max_length=254)
    parent_or_guardian_phone = serializers.CharField(min_length=9, max_length=16, validators=[validate_e164_phone])
    learning_support_required = StrictBooleanField()
    diagnosed_learning_difficulty = StrictBooleanField()
    diagnosis_details = serializers.CharField(max_length=500, allow_blank=True, required=False, default="", trim_whitespace=True)
    consent_to_data_processing = StrictBooleanField()
    consent_to_contact = StrictBooleanField()
    emergency_contact_available = StrictBooleanField()
    dcyn = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = StudentOnboarding
        fields = (
            "id", "external_reference", "first_name", "last_name", "date_of_birth",
            "parent_or_guardian_name", "parent_or_guardian_email", "parent_or_guardian_phone",
            "learning_support_required", "diagnosed_learning_difficulty", "diagnosis_details",
            "consent_to_data_processing", "consent_to_contact", "emergency_contact_available",
            "created_at", "dcyn",
        )
        read_only_fields = ("id", "created_at", "dcyn")

    def validate(self, attrs: dict) -> dict:
        diagnosed = attrs.get("diagnosed_learning_difficulty")
        details = attrs.get("diagnosis_details", "")
        if diagnosed and not details:
            raise serializers.ValidationError({"diagnosis_details": "This field is required when diagnosis is true."})
        if not diagnosed and details:
            raise serializers.ValidationError({"diagnosis_details": "This field must be empty when diagnosis is false."})
        if attrs.get("consent_to_data_processing") is not True:
            raise serializers.ValidationError({"consent_to_data_processing": "Explicit consent must be true."})
        return attrs

    def get_dcyn(self, instance: StudentOnboarding | Mapping) -> dict[str, str]:
        if isinstance(instance, Mapping):
            data = instance
        else:
            fields = ("learning_support_required", "diagnosed_learning_difficulty", "consent_to_data_processing", "consent_to_contact", "emergency_contact_available")
            data = {field: getattr(instance, field) for field in fields}
        return evaluate_dcyn(data).as_dict()
