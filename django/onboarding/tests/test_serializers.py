from datetime import date

from django.test import SimpleTestCase

from onboarding.dcyn import evaluate_dcyn
from onboarding.serializers import StudentOnboardingSerializer


def valid_payload() -> dict:
    return {
        "external_reference": "STUDENT-0001", "first_name": "Asha", "last_name": "Rao",
        "date_of_birth": date(date.today().year - 10, 1, 15).isoformat(),
        "parent_or_guardian_name": "Mira Rao", "parent_or_guardian_email": "mira.rao@example.com",
        "parent_or_guardian_phone": "+919876543210", "learning_support_required": True,
        "diagnosed_learning_difficulty": True,
        "diagnosis_details": "Dyslexia diagnosis recorded by a licensed clinician.",
        "consent_to_data_processing": True, "consent_to_contact": True,
        "emergency_contact_available": True,
    }


class StudentOnboardingSerializerTests(SimpleTestCase):
    def test_accepts_valid_payload(self):
        serializer = StudentOnboardingSerializer(data=valid_payload())
        self.assertTrue(serializer.is_valid(), serializer.errors)

    def test_rejects_string_instead_of_json_boolean(self):
        payload = valid_payload(); payload["consent_to_contact"] = "yes"
        serializer = StudentOnboardingSerializer(data=payload)
        self.assertFalse(serializer.is_valid()); self.assertIn("consent_to_contact", serializer.errors)

    def test_requires_details_when_diagnosis_is_true(self):
        payload = valid_payload(); payload["diagnosis_details"] = ""
        serializer = StudentOnboardingSerializer(data=payload)
        self.assertFalse(serializer.is_valid()); self.assertIn("diagnosis_details", serializer.errors)

    def test_rejects_details_when_diagnosis_is_false(self):
        payload = valid_payload(); payload["diagnosed_learning_difficulty"] = False
        serializer = StudentOnboardingSerializer(data=payload)
        self.assertFalse(serializer.is_valid()); self.assertIn("diagnosis_details", serializer.errors)

    def test_requires_explicit_data_consent(self):
        payload = valid_payload(); payload["consent_to_data_processing"] = False
        serializer = StudentOnboardingSerializer(data=payload)
        self.assertFalse(serializer.is_valid()); self.assertIn("consent_to_data_processing", serializer.errors)

    def test_rejects_unknown_fields(self):
        payload = valid_payload(); payload["unreviewed_manual_note"] = "accept anyway"
        serializer = StudentOnboardingSerializer(data=payload)
        self.assertFalse(serializer.is_valid()); self.assertIn("unreviewed_manual_note", serializer.errors)

    def test_dcyn_returns_only_binary_decisions(self):
        result = evaluate_dcyn(valid_payload()).as_dict()
        self.assertEqual(set(result.values()), {"YES"})
