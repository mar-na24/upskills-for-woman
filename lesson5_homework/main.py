"""Точка входу. Запуск з кореня: python main.py
Або з іншої папки: python student_grades_NAUMENKO/main.py"""
import sys

from app import config
from app.data_loader import load_grades
from app.exceptions import GradesAppError
from app.report import format_report
from app.services import average_by_student, average_by_subject, overall_summary
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def main() -> int:
    try:
        records, warnings = load_grades(config.DATA_FILE)
        summary = overall_summary(records)
        by_student = average_by_student(records)
        by_subject = average_by_subject(records)
    except GradesAppError as error:
        print(f"Помилка даних: {error}")
        return 1
    except ValueError as error:
        print(f"Помилка розрахунку: {error}")
        return 1

    print(format_report(summary, by_student, by_subject, warnings))
    return 0


if __name__ == "__main__":
    sys.exit(main())
