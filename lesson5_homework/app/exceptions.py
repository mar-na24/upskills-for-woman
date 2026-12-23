"""Власні винятки програми. Одна назва = один тип проблеми."""


class GradesAppError(Exception):
    """Базова помилка програми аналізу оцінок."""


class DataFileError(GradesAppError):
    """Файл із даними не знайдено або його не можна прочитати."""


class InvalidRecordError(GradesAppError):
    """Рядок у файлі даних має некоректний формат або неприпустиме значення."""
