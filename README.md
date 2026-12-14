# Практикум 04 — Модуль «Телеконсультація» (Варіант 16)

Модуль реалізує предметну логіку телеконсультації між лікарем і пацієнтом з контролем обов'язкового висновку для завершення та обмеженням тривалості до 20 хвилин.

## Діаграма класів UML

```mermaid
classDiagram
    class Doctor {
        +str id
        +str name
        +str specialty
    }

    class Patient {
        +str id
        +str name
    }

    class Teleconsultation {
        +str id
        +Doctor doctor
        +Patient patient
        +datetime started_at
        +datetime ended_at
        +str conclusion
        +add_conclusion(text) None
        +complete(now) None
        +duration_minutes(now) float
    }

    Teleconsultation "*" --> "1" Doctor : лікар
    Teleconsultation "*" --> "1" Patient : пацієнт