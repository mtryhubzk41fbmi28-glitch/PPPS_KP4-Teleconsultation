from datetime import datetime, timedelta
import pytest

from teleconsultation import (
    ConsultationDurationExceededError,
    Doctor,
    MissingConclusionError,
    Patient,
    Teleconsultation,
)


@pytest.fixture
def sample_entities() -> tuple[Doctor, Patient, datetime]:
    doctor = Doctor(id="D-1", name="Іванова Н.М.", specialty="терапевт")
    patient = Patient(id="P-1", name="Сидоренко А.С.")
    started_at = datetime(2026, 12, 14, 9, 0, 0)
    return doctor, patient, started_at


def test_use_case_start_consultation(sample_entities: tuple[Doctor, Patient, datetime]) -> None:
    doctor, patient, started_at = sample_entities
    c = Teleconsultation("C-1", doctor, patient, started_at)
    assert c.id == "C-1"
    assert c.doctor == doctor
    assert c.patient == patient
    assert c.started_at == started_at
    assert c.ended_at is None
    assert c.conclusion is None


def test_use_case_add_conclusion(sample_entities: tuple[Doctor, Patient, datetime]) -> None:
    doctor, patient, started_at = sample_entities
    c = Teleconsultation("C-2", doctor, patient, started_at)
    c.add_conclusion("  Рекомендовано спокій та рясне пиття.  ")
    assert c.conclusion == "Рекомендовано спокій та рясне пиття."


def test_use_case_complete_consultation(sample_entities: tuple[Doctor, Patient, datetime]) -> None:
    doctor, patient, started_at = sample_entities
    c = Teleconsultation("C-3", doctor, patient, started_at)
    c.add_conclusion("Скарг немає.")
    ended_at = started_at + timedelta(minutes=12)
    c.complete(ended_at)
    assert c.ended_at == ended_at
    assert c.duration_minutes(ended_at) == pytest.approx(12.0)


def test_cannot_complete_without_conclusion_raises(
    sample_entities: tuple[Doctor, Patient, datetime],
) -> None:
    doctor, patient, started_at = sample_entities
    c = Teleconsultation("C-4", doctor, patient, started_at)
    with pytest.raises(MissingConclusionError):
        c.complete(started_at + timedelta(minutes=10))


def test_cannot_complete_after_20_minutes_raises(
    sample_entities: tuple[Doctor, Patient, datetime],
) -> None:
    doctor, patient, started_at = sample_entities
    c = Teleconsultation("C-5", doctor, patient, started_at)
    c.add_conclusion("Консультацію проведено.")
    with pytest.raises(ConsultationDurationExceededError):
        c.complete(started_at + timedelta(minutes=20, seconds=1))


def test_boundary_exactly_20_minutes_is_allowed(
    sample_entities: tuple[Doctor, Patient, datetime],
) -> None:
    doctor, patient, started_at = sample_entities
    c = Teleconsultation("C-6", doctor, patient, started_at)
    c.add_conclusion("Висновок у межах ліміту.")
    boundary_end = started_at + timedelta(minutes=20)
    c.complete(boundary_end)
    assert c.ended_at == boundary_end
    assert c.duration_minutes(boundary_end) == pytest.approx(20.0)

# Unit tests for Teleconsultation module (variant 16)
