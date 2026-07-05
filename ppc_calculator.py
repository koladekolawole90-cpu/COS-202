"""
COS202 - Solution 2
Personal Pocket CGPA Calculator (PPC)

Uses Python's selection (if / elif / else) control statements to:
  - convert a score to a letter grade and grade point
  - compute a semester GPA from course units and scores
  - classify the resulting GPA into a class of degree
"""

import os


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def display_header():
    clear_screen()
    print("=" * 55)
    print("PERSONAL POCKET CGPA CALCULATOR (PPC)".center(55))
    print("=" * 55)


# ---------- selection-statement logic ----------

def get_grade_point(score):
    """5-point grading scale using if / elif selection."""
    if score >= 70:
        return 5, "A"
    elif score >= 60:
        return 4, "B"
    elif score >= 50:
        return 3, "C"
    elif score >= 45:
        return 2, "D"
    elif score >= 40:
        return 1, "E"
    else:
        return 0, "F"


def classify_cgpa(gpa):
    """Class of degree using if / elif selection."""
    if gpa >= 4.50:
        return "First Class"
    elif gpa >= 3.50:
        return "Second Class Upper"
    elif gpa >= 2.40:
        return "Second Class Lower"
    elif gpa >= 1.50:
        return "Third Class"
    elif gpa >= 1.00:
        return "Pass"
    else:
        return "Fail"


# ---------- input helpers ----------

def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Please enter a positive whole number.")
                continue
            return value
        except ValueError:
            print("Invalid input. Enter a whole number.")


def get_units(prompt):
    return get_positive_int(prompt)


def get_score(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value < 0 or value > 100:
                print("Score must be between 0 and 100.")
                continue
            return value
        except ValueError:
            print("Invalid input. Enter a number between 0 and 100.")


# ---------- core workflow ----------

def calculate_semester():
    num_courses = get_positive_int("\nHow many courses this semester? ")
    total_units = 0
    total_points = 0
    courses = []

    for i in range(num_courses):
        print(f"\n--- Course {i + 1} ---")
        code = input("Course code (e.g. COS202): ").strip().upper()
        units = get_units("Course units    : ")
        score = get_score("Score (0-100)   : ")
        point, letter = get_grade_point(score)
        weighted = point * units

        total_units += units
        total_points += weighted
        courses.append((code, units, score, letter, point, weighted))

    gpa = total_points / total_units if total_units > 0 else 0
    return courses, total_units, total_points, gpa


def display_result(courses, total_units, total_points, gpa):
    display_header()
    print(f"\n{'Course':<10}{'Units':<8}{'Score':<8}{'Grade':<8}{'GP':<6}{'Weighted':<10}")
    print("-" * 55)
    for code, units, score, letter, point, weighted in courses:
        print(f"{code:<10}{units:<8}{score:<8.1f}{letter:<8}{point:<6}{weighted:<10}")
    print("-" * 55)
    print(f"Total Units        : {total_units}")
    print(f"Total Grade Points : {total_points}")
    print(f"\nSemester GPA       : {gpa:.2f}")
    print(f"Classification     : {classify_cgpa(gpa)}")
    print("-" * 55)


def show_grading_scale():
    display_header()
    print("\nGRADING SCALE (5-Point System)")
    print("-" * 40)
    print("  70 - 100  ->  A  (5 points)")
    print("  60 - 69   ->  B  (4 points)")
    print("  50 - 59   ->  C  (3 points)")
    print("  45 - 49   ->  D  (2 points)")
    print("  40 - 44   ->  E  (1 point)")
    print("  0  - 39   ->  F  (0 points)")
    print("-" * 40)
    print("\nCLASS OF DEGREE")
    print("-" * 40)
    print("  4.50 - 5.00  ->  First Class")
    print("  3.50 - 4.49  ->  Second Class Upper")
    print("  2.40 - 3.49  ->  Second Class Lower")
    print("  1.50 - 2.39  ->  Third Class")
    print("  1.00 - 1.49  ->  Pass")
    print("  below 1.00   ->  Fail")
    print("-" * 40)


def main():
    while True:
        display_header()
        print("\n  [1]    Calculate Semester GPA")
        print("  [2]    View Grading Scale")
        print("  [OFF]  Exit")
        choice = input("\nSelect option: ").strip()

        if choice.upper() == "OFF":
            clear_screen()
            print("PPC switched OFF. Keep grinding toward that CGPA goal!")
            break
        elif choice == "1":
            courses, total_units, total_points, gpa = calculate_semester()
            display_result(courses, total_units, total_points, gpa)
            input("\nPress Enter to return to menu...")
        elif choice == "2":
            show_grading_scale()
            input("\nPress Enter to return to menu...")
        else:
            print("\nInvalid choice. Pick 1, 2, or OFF.")
            input("Press Enter to continue...")


if __name__ == "__main__":
    main()
