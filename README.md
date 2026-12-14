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

    ## CI

У репозиторії налаштовано конвеєр GitHub Actions (`.github/workflows/ci.yml`), який автоматично запускається на кожен `push` і `pull_request` у гілку `main`[cite: 16]:

1. **test** — встановлює `pytest` і виконує 6 модульних тестів (`python -m pytest -v`)[cite: 16, 17].
2. **build** — виконується лише після успішного завершення `test`, збирає Docker-образ `kp4-teleconsultation:ci` з `Dockerfile`, запускає контейнер і перевіряє збіг його виводу з `python3 main.py`[cite: 16, 17].

### Локальний запуск через Docker

```powershell
docker build -t kp4-teleconsultation:ci .
docker run --rm kp4-teleconsultation:ci