"""Central configuration for the Student Gradebook & Performance Analyzer.

Everything that a marker might reasonably want to change (subject list,
maximum mark, grade boundaries, database location) lives here so the rest of
the application never hard-codes a subject or a grade threshold.
"""

from pathlib import Path

# Fixed subject list for the whole class. Subjects are not editable at runtime.
SUBJECTS = ["Python", "Database", "Computer Networks", "Web Technology"]

MAX_MARK_PER_SUBJECT = 100.0
MAX_TOTAL_MARKS = MAX_MARK_PER_SUBJECT * len(SUBJECTS)

PROJECT_ROOT = Path(__file__).resolve().parent
DATABASE_PATH = PROJECT_ROOT / "gradebook.db"

# (minimum percentage, grade) ordered from highest to lowest.
GRADE_SCALE = [
    (90.0, "A+"),
    (80.0, "A"),
    (70.0, "B"),
    (60.0, "C"),
    (50.0, "D"),
    (0.0, "F"),
]
