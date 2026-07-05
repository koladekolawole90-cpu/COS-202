r"""
COS202 - Solution 1
Mathematical Calculator (MC)

Supports: + - / \ * ^ % C(lear) OFF(exit)
"""

import os


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def display_menu(result=None):
    clear_screen()
    print("=" * 50)
    print("MATHEMATICAL CALCULATOR (MC)".center(50))
    print("=" * 50)
    if result is not None:
        print(f"\n  RESULT = {result}\n")
    print("-" * 50)
    print("  [+]    Addition")
    print("  [-]    Subtraction")
    print("  [/]    Division (true)")
    print("  [\\]    Division (floor)")
    print("  [*]    Multiplication")
    print("  [^]    Exponentiation (power)")
    print("  [%]    Modulus (remainder)")
    print("  [C]    Clear")
    print("  [OFF]  Exit calculator")
    print("-" * 50)


def get_numbers():
    """Prompt for two numeric operands, re-asking on bad input."""
    while True:
        try:
            a = float(input("Enter first number : "))
            b = float(input("Enter second number: "))
            return a, b
        except ValueError:
            print("\nInvalid input. Numbers only, please.")
            input("Press Enter to try again...")


def format_result(value):
    """Show whole numbers without a trailing .0"""
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return round(value, 6) if isinstance(value, float) else value


def main():
    result = None
    valid_ops = {"+", "-", "/", "\\", "*", "^", "%"}

    while True:
        display_menu(result)
        choice = input("Select operation: ").strip()
        upper_choice = choice.upper()

        if upper_choice == "OFF":
            clear_screen()
            print("Calculator switched OFF. Goodbye!")
            break

        if upper_choice == "C":
            result = None
            continue

        if choice not in valid_ops:
            print("\nInvalid choice. Pick one of + - / \\ * ^ % C OFF")
            input("Press Enter to continue...")
            continue

        a, b = get_numbers()

        try:
            if choice == "+":
                result = format_result(a + b)
            elif choice == "-":
                result = format_result(a - b)
            elif choice == "*":
                result = format_result(a * b)
            elif choice == "/":
                if b == 0:
                    raise ZeroDivisionError
                result = format_result(a / b)
            elif choice == "\\":
                if b == 0:
                    raise ZeroDivisionError
                result = format_result(a // b)
            elif choice == "^":
                result = format_result(a ** b)
            elif choice == "%":
                if b == 0:
                    raise ZeroDivisionError
                result = format_result(a % b)
        except ZeroDivisionError:
            print("\nError: division/modulus by zero is undefined.")
            input("Press Enter to continue...")
            result = None
            continue

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
