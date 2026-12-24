"""ШАР ЛОГІКИ: розрахунки статистики за валідними записами."""
from collections import defaultdict


def average_by_student(records: list[dict[str, object]]) -> dict[str, float]:
    """Обчислює середній бал для кожного учня."""
    grouped: dict[str, list[int]] = defaultdict(list)
    for item in records:
        grouped[str(item["student"])].append(int(item["grade"]))
    return {name: round(sum(vals) / len(vals), 2) for name, vals in sorted(grouped.items())}


def average_by_subject(records: list[dict[str, object]]) -> dict[str, float]:
    """Обчислює середній бал для кожного предмета."""
    grouped: dict[str, list[int]] = defaultdict(list)
    for item in records:
        grouped[str(item["subject"])].append(int(item["grade"]))
    return {subj: round(sum(vals) / len(vals), 2) for subj, vals in sorted(grouped.items())}


def overall_summary(records: list[dict[str, object]]) -> dict[str, object]:
    """Загальний середній бал та лідер за середнім балом."""
    if not records:
        raise ValueError("немає жодного коректного запису для розрахунків")
    all_grades = [int(item["grade"]) for item in records]
    student_avgs = average_by_student(records)
    top_student = max(student_avgs, key=lambda name: student_avgs[name])
    return {
        "count": len(all_grades),
        "overall_avg": round(sum(all_grades) / len(all_grades), 2),
        "min_grade": min(all_grades),
        "max_grade": max(all_grades),
        "top_student": top_student,
        "top_avg": student_avgs[top_student],
    }
