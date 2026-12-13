def to_oct(num: int) -> str:
    if num == 0:
        return "0"
    negative = num < 0
    value = abs(num)
    digits = []
    while value > 0:
        digits.append(str(value % 8))
        value //= 8
    if negative:
        digits.append("-")
    return "".join(reversed(digits))


def print_guide() -> None:
    print("\n--- OCTAL (BASE 8) INSTRUCTIONS & EXAMPLES ---")
    print("Instructions:")
    print("  1. Use only the digits 0 through 7 (no 8 or 9; a negative sign is allowed).")
    print("  2. It performs Addition (+), Subtraction (-), Multiplication (*), and Division (/).")
    print("  3. Type 'help' or '?' at any input prompt to view this guide again.")
    print("Examples:")
    print("  First: 17, Second: 5")
    print("    17 + 5 = 24")
    print("    17 - 5 = 12")
    print("    17 * 5 = 123")
    print("    17 / 5 = 3 (rem: 2)")
    print("----------------------------------------------")


def main() -> None:
    print("=== Octal Operations Calculator (Base 8) ===")
    print_guide()

    while True:
        a_str = input("\nEnter first octal number (or 'help'): ").strip()
        if a_str.lower() in ("help", "?"):
            print_guide()
            continue

        b_str = input("Enter second octal number (or 'help'): ").strip()
        if b_str.lower() in ("help", "?"):
            print_guide()
            continue

        try:
            a = int(a_str, 8)
            b = int(b_str, 8)

            print("\nResults (Octal):")
            print(f"  {a_str} + {b_str} = {to_oct(a + b)}")
            print(f"  {a_str} - {b_str} = {to_oct(a - b)}")
            print(f"  {a_str} * {b_str} = {to_oct(a * b)}")

            if b == 0:
                print(f"  {a_str} / {b_str} = Undefined (division by zero)")
            else:
                q = to_oct(int(a / b))
                r = to_oct(a % b)
                print(f"  {a_str} / {b_str} = {q} (rem: {r})")
        except ValueError:
            print("Invalid octal input! Gamita lang ang digits 0 hangtod 7.")

        again = input("\nDo you want to compute anything else in Octal? (y/n): ").strip().lower()
        if again not in ("y", "yes", "oo"):
            print("You have exited the Octal calculator..")
            break


if __name__ == "__main__":
    main()