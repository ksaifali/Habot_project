# Student onboarding schema mapping

The assessment references a JSON payload but does not provide it. This proposed contract must be reconciled with the real payload before production use.

| JSON field | Exact validation | BigQuery type |
| --- | --- | --- |
| `external_reference` | Uppercase letters, digits and hyphens; 6–36 | `STRING REQUIRED` |
| `first_name`, `last_name` | Names; 1–50 | `STRING REQUIRED` |
| `date_of_birth` | ISO date; age 3–25 inclusive | `DATE REQUIRED` |
| `parent_or_guardian_name` | Name; 2–100 | `STRING REQUIRED` |
| `parent_or_guardian_email` | Email; maximum 254 | `STRING REQUIRED` |
| `parent_or_guardian_phone` | E.164; 8–15 digits after `+` | `STRING REQUIRED` |
| `learning_support_required` | Strict JSON boolean | `BOOLEAN REQUIRED` |
| `diagnosed_learning_difficulty` | Strict JSON boolean | `BOOLEAN REQUIRED` |
| `diagnosis_details` | 0–500; present exactly when diagnosed | `STRING REQUIRED` |
| `consent_to_data_processing` | Strict boolean; must be true | `BOOLEAN REQUIRED` |
| `consent_to_contact` | Strict JSON boolean | `BOOLEAN REQUIRED` |
| `emergency_contact_available` | Strict JSON boolean | `BOOLEAN REQUIRED` |

Unknown keys are rejected to prevent silent drift across DRF, Pub/Sub, and BigQuery.

## DCYN rules

| Decision | YES exactly when |
| --- | --- |
| `learning_need_identified` | Support is required OR a difficulty is diagnosed |
| `diagnosis_evidence_required` | A difficulty is diagnosed |
| `contact_authorized` | Contact consent is true |
| `onboarding_accepted` | Data consent, emergency contact, and learning need are all present |

Every other state is `NO`; there is no null or manual-review outcome.
