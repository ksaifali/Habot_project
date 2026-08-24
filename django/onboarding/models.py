import uuid

from django.db import models
from django.db.models import Q


class StudentOnboarding(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    external_reference = models.CharField(max_length=36, unique=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    date_of_birth = models.DateField()
    parent_or_guardian_name = models.CharField(max_length=100)
    parent_or_guardian_email = models.EmailField(max_length=254)
    parent_or_guardian_phone = models.CharField(max_length=16)
    learning_support_required = models.BooleanField()
    diagnosed_learning_difficulty = models.BooleanField()
    diagnosis_details = models.CharField(max_length=500, blank=True)
    consent_to_data_processing = models.BooleanField()
    consent_to_contact = models.BooleanField()
    emergency_contact_available = models.BooleanField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.CheckConstraint(condition=Q(consent_to_data_processing=True), name="onboarding_requires_data_consent"),
            models.CheckConstraint(
                condition=Q(diagnosed_learning_difficulty=False, diagnosis_details="") | (Q(diagnosed_learning_difficulty=True) & ~Q(diagnosis_details="")),
                name="diagnosis_details_match_diagnosis_flag",
            ),
        ]

    def __str__(self) -> str:
        return self.external_reference
