"""ШАР ПОКАЗУ: форматування текстового звіту для консолі."""


def format_report(
    summary: dict[str, object],
    by_student: dict[str, float],
    by_subject: dict[str, float],
    warnings: list[str],
) -> str:
    lines = [
        "Звіт про успішність учнів",
        "=" * 38,
        f"Коректних записів: {summary['count']}",
        f"Загальний середній бал: {summary['overall_avg']}",
        f"Мінімум / максимум: {summary['min_grade']} / {summary['max_grade']}",
        f"Найвищий середній бал: {summary['top_student']} ({summary['top_avg']})",
        "",
        "Середній бал за учнями:",
        "-" * 38,
    ]
    for student, avg in by_student.items():
        lines.append(f"  {student:<20} {avg:>5.2f}")

    lines.extend(["", "Середній бал за предметами:", "-" * 38])
    for subject, avg in by_subject.items():
        lines.append(f"  {subject:<20} {avg:>5.2f}")

    if warnings:
        lines.extend(["", f"Попередження (пропущено рядків: {len(warnings)}):", "-" * 38])
        lines.extend(f"  - {w}" for w in warnings)
    return "\n".join(lines)
