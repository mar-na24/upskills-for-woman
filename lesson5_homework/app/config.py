"""Налаштування та шляхи. Усі шляхи будуються через pathlib від Path(__file__),
тому програма однаково працює з будь-якої робочої директорії."""
from pathlib import Path

# config.py лежить у app/, тому корінь проєкту на рівень вище
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_FILE = DATA_DIR / "grades.csv"
MIN_GRADE = 1
MAX_GRADE = 12
