#!/usr/bin/env python3
"""Student Grade Calculator

Weighted grading with a simple interactive CLI.
Run:  python grade_calculator.py
"""

import csv
import statistics
from dataclasses import dataclass, field

# Category -> weight (must add up to 100)
WEIGHTS = {
    "homework": 20,
    "quizzes": 20,
    "midterm": 25,
    "final": 35,
}

# (minimum percentage, letter, grade points)
GRADE_SCALE = [
    (90, "A", 4.0),
    (80, "B", 3.0),
    (70, "C", 2.0),
    (60, "D", 1.0),
    (0, "F", 0.0),
]


@dataclass
class Student:
    name: str
    scores: dict = field(default_factory=lambda: {c: [] for c in WEIGHTS})

    def add_score(self, category: str, score: float) -> None:
        if category not in WEIGHTS:
            raise ValueError(f"Unknown category: {category}")
        if not 0 <= score <= 100:
            raise ValueError("Score must be between 0 and 100")
        self.scores[category].append(score)

    def category_average(self, category: str):
        values = self.scores[category]
        return sum(values) / len(values) if values else None

    def final_percentage(self) -> float:
        """Weighted average. Categories with no scores are excluded and
        the remaining weights are rescaled, so a missing final doesn't
        silently count as zero."""
        total, weight_used = 0.0, 0
        for category, weight in WEIGHTS.items():
            avg = self.category_average(category)
            if avg is not None:
                total += avg * weight
                weight_used += weight
        return total / weight_used if weight_used else 0.0

    def letter_grade(self):
        pct = self.final_percentage()
        for minimum, letter, points in GRADE_SCALE:
            if pct >= minimum:
                return letter, points
        return "F", 0.0


def class_stats(students):
    pcts = [s.final_percentage() for s in students]
    if not pcts:
        return {}
    return {
        "count": len(pcts),
        "mean": statistics.mean(pcts),
        "median": statistics.median(pcts),
        "highest": max(pcts),
        "lowest": min(pcts),
    }


def print_report(student: Student) -> None:
    print(f"\n=== {student.name} ===")
    for category, weight in WEIGHTS.items():
        avg = student.category_average(category)
        shown = f"{avg:6.2f}" if avg is not None else "   n/a"
        print(f"  {category:<10} ({weight:>2}%)  avg: {shown}  scores: {student.scores[category]}")
    letter, points = student.letter_grade()
    print(f"  Final: {student.final_percentage():.2f}%  |  Grade: {letter}  |  GPA points: {points}")


def export_csv(students, path="grades.csv") -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", *WEIGHTS.keys(), "Final %", "Grade"])
        for s in students:
            avgs = [
                f"{a:.2f}" if (a := s.category_average(c)) is not None else ""
                for c in WEIGHTS
            ]
            writer.writerow([s.name, *avgs, f"{s.final_percentage():.2f}", s.letter_grade()[0]])
    print(f"Exported {len(students)} student(s) to {path}")


# ---------- CLI helpers ----------

def read_float(prompt: str) -> float:
    while True:
        try:
            value = float(input(prompt))
            if 0 <= value <= 100:
                return value
            print("  Enter a number between 0 and 100.")
        except ValueError:
            print("  Invalid number, try again.")


def pick_student(students):
    if not students:
        print("No students yet. Add one first.")
        return None
    for i, s in enumerate(students, 1):
        print(f"  {i}. {s.name}")
    try:
        return students[int(input("Select student #: ")) - 1]
    except (ValueError, IndexError):
        print("Invalid selection.")
        return None


def enter_scores(student: Student) -> None:
    cats = list(WEIGHTS)
    while True:
        for i, c in enumerate(cats, 1):
            print(f"  {i}. {c}")
        choice = input("Category # (blank to finish): ").strip()
        if not choice:
            return
        try:
            category = cats[int(choice) - 1]
        except (ValueError, IndexError):
            print("Invalid category.")
            continue
        student.add_score(category, read_float(f"  {category} score (0-100): "))


MENU = """
--- Grade Calculator ---
1. Add student
2. Enter scores
3. Show student report
4. Show class summary
5. Export to CSV
0. Quit
"""


def main() -> None:
    assert sum(WEIGHTS.values()) == 100, "Weights must total 100"
    students = []
    while True:
        print(MENU)
        choice = input("Choose: ").strip()
        if choice == "1":
            name = input("Student name: ").strip()
            if name:
                students.append(Student(name))
        elif choice == "2":
            if s := pick_student(students):
                enter_scores(s)
        elif choice == "3":
            if s := pick_student(students):
                print_report(s)
        elif choice == "4":
            stats = class_stats(students)
            if stats:
                print(f"\nStudents: {stats['count']} | Mean: {stats['mean']:.2f}% | "
                      f"Median: {stats['median']:.2f}% | "
                      f"High: {stats['highest']:.2f}% | Low: {stats['lowest']:.2f}%")
            else:
                print("No data yet.")
        elif choice == "5":
            export_csv(students)
        elif choice == "0":
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
