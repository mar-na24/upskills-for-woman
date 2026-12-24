"""ШАР ДАНИХ: читання CSV та валідація кожного рядка."""
import csv
from pathlib import Path

from app.config import MAX_GRADE, MIN_GRADE
from app.exceptions import DataFileError, InvalidRecordError


def parse_row(row: dict[str, str]) -> dict[str, object]:
    """Перетворює рядок CSV на словник запису або піднімає InvalidRecordError."""
    if "student" not in row or "subject" not in row or "grade" not in row:
        missing = [col for col in ("student", "subject", "grade") if col not in row]
        raise InvalidRecordError(f"відсутній обов'язковий стовпець: {', '.join(missing)}")

    student = (row["student"] or "").strip()
    subject = (row["subject"] or "").strip()
    raw_grade = (row["grade"] or "").strip()

    if not student:
        raise InvalidRecordError("порожнє ім'я учня")
    if not subject:
        raise InvalidRecordError("порожня назва предмета")
    if not raw_grade:
        raise InvalidRecordError("порожня оцінка")

    try:
        grade = int(raw_grade)
    except ValueError as error:
        raise InvalidRecordError(f"оцінка не є цілим числом: {raw_grade!r}") from error

    if not (MIN_GRADE <= grade <= MAX_GRADE):
        raise InvalidRecordError(
            f"оцінка {grade} поза допустимим діапазоном [{MIN_GRADE}; {MAX_GRADE}]"
        )

    return {"student": student, "subject": subject, "grade": grade}


def load_grades(path: Path) -> tuple[list[dict[str, object]], list[str]]:
    """Читає CSV-файл і повертає (валідні записи, попередження про пропущені рядки)."""
    try:
        with path.open(mode="r", encoding="utf-8", newline="") as file:
            rows = list(csv.DictReader(file))
    except FileNotFoundError as error:
        raise DataFileError(f"Файл із даними не знайдено: {path}") from error
    except PermissionError as error:
        raise DataFileError(f"Немає доступу до файлу: {path}") from error

    records: list[dict[str, object]] = []
    warnings: list[str] = []
    for line_number, row in enumerate(rows, start=2):  # рядок 1 — заголовок
        try:
            records.append(parse_row(row))
        except InvalidRecordError as error:
            warnings.append(f"рядок {line_number}: {error} — пропущено")
    return records, warnings
