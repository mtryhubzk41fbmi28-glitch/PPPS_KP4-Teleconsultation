from datetime import datetime, timedelta

from teleconsultation import (
    ConsultationDurationExceededError,
    Doctor,
    MissingConclusionError,
    Patient,
    Teleconsultation,
)


def run_use_cases() -> None:
    doctor = Doctor(id="D-16", name="Коваленко І.П.", specialty="сімейний лікар")
    patient = Patient(id="P-104", name="Мельник О.В.")
    start_time = datetime(2026, 12, 14, 10, 0, 0)

    # Юз-кейс 1: Розпочати консультацію
    consultation = Teleconsultation(
        consultation_id="TC-001",
        doctor=doctor,
        patient=patient,
        started_at=start_time,
    )
    print(f"[Юз-кейс 1] Розпочато консультацію {consultation.id} о {consultation.started_at}")

    # Спроба завершити без висновку (порушення правила)
    try:
        consultation.complete(start_time + timedelta(minutes=10))
    except MissingConclusionError as exc:
        print(f"[Порушення правила] Завершення заблоковано: {exc}")

    # Юз-кейс 2: Додати висновок
    consultation.add_conclusion("Стан задовільний, рекомендовано контроль АТ та повторний зв'язок за 3 дні.")
    print(f"[Юз-кейс 2] Додано висновок: {consultation.conclusion}")

    # Юз-кейс 3: Завершити консультацію (у межах 20 хвилин)
    end_time = start_time + timedelta(minutes=15)
    consultation.complete(end_time)
    print(
        f"[Юз-кейс 3] Консультацію завершено о {consultation.ended_at} "
        f"(тривалість: {consultation.duration_minutes(end_time):.1f} хв)"
    )

    # Додатковий приклад порушення правила тривалості (> 20 хвилин)
    long_consultation = Teleconsultation(
        consultation_id="TC-002",
        doctor=doctor,
        patient=patient,
        started_at=start_time,
    )
    long_consultation.add_conclusion("Первинна консультація проведена.")
    try:
        long_consultation.complete(start_time + timedelta(minutes=21))
    except ConsultationDurationExceededError as exc:
        print(f"[Порушення правила] Перевищено ліміт часу: {exc}")


if __name__ == "__main__":
    run_use_cases()