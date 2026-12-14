from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


MAX_DURATION_MINUTES = 20


class ConsultationError(Exception):
    """Базовий виняток модуля телеконсультації."""


class MissingConclusionError(ConsultationError):
    """Виникає при спробі завершити консультацію без висновку."""


class ConsultationDurationExceededError(ConsultationError):
    """Виникає при перевищенні допустимої тривалості консультації (20 хвилин)."""


@dataclass(frozen=True)
class Doctor:
    id: str
    name: str
    specialty: str


@dataclass(frozen=True)
class Patient:
    id: str
    name: str


class Teleconsultation:
    def __init__(
        self,
        consultation_id: str,
        doctor: Doctor,
        patient: Patient,
        started_at: datetime,
    ) -> None:
        if not consultation_id.strip():
            raise ValueError("Ідентифікатор консультації не може бути порожнім.")
        self.id = consultation_id
        self.doctor = doctor
        self.patient = patient
        self.started_at = started_at
        self.ended_at: datetime | None = None
        self.conclusion: str | None = None

    def add_conclusion(self, text: str) -> None:
        cleaned = text.strip()
        if not cleaned:
            raise ValueError("Висновок консультації не може бути порожнім.")
        if self.ended_at is not None:
            raise ConsultationError("Неможливо змінити висновок після завершення консультації.")
        self.conclusion = cleaned

    def duration_minutes(self, now: datetime) -> float:
        reference_time = self.ended_at if self.ended_at is not None else now
        if reference_time < self.started_at:
            raise ValueError("Час перевірки не може бути раніше часу початку консультації.")
        return (reference_time - self.started_at).total_seconds() / 60.0

    def complete(self, now: datetime) -> None:
        if self.ended_at is not None:
            raise ConsultationError("Консультацію вже завершено.")
        if not self.conclusion:
            raise MissingConclusionError("Неможливо завершити консультацію без висновку.")
        if self.duration_minutes(now) > MAX_DURATION_MINUTES:
            raise ConsultationDurationExceededError(
                f"Тривалість консультації перевищує {MAX_DURATION_MINUTES} хвилин."
            )
        self.ended_at = now