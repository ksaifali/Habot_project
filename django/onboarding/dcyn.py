from dataclasses import dataclass
from enum import StrEnum
from typing import Mapping


class BinaryDecision(StrEnum):
    YES = "YES"
    NO = "NO"


def binary(value: bool) -> BinaryDecision:
    return BinaryDecision.YES if value else BinaryDecision.NO


@dataclass(frozen=True)
class DCYNResult:
    learning_need_identified: BinaryDecision
    diagnosis_evidence_required: BinaryDecision
    contact_authorized: BinaryDecision
    onboarding_accepted: BinaryDecision

    def as_dict(self) -> dict[str, str]:
        return {name: value.value for name, value in self.__dict__.items()}


def evaluate_dcyn(data: Mapping[str, object]) -> DCYNResult:
    learning_need = bool(data["learning_support_required"]) or bool(data["diagnosed_learning_difficulty"])
    accepted = bool(data["consent_to_data_processing"]) and bool(data["emergency_contact_available"]) and learning_need
    return DCYNResult(
        learning_need_identified=binary(learning_need),
        diagnosis_evidence_required=binary(bool(data["diagnosed_learning_difficulty"])),
        contact_authorized=binary(bool(data["consent_to_contact"])),
        onboarding_accepted=binary(accepted),
    )
