def print_guide() -> None:
    print("\n--- DECIMAL (BASE 10) INSTRUCTIONS & EXAMPLES ---")
    print("Instructions:")
    print("  1. Enter whole integers using digits 0 through 9 (a negative sign is allowed).")
    print("  2. It performs Addition (+), Subtraction (-), Multiplication (*), and Division (/).")
    print("  3. Type 'help' or '?' at any input prompt to view this guide again.")
    print("Examples:")
    print("  First: 25, Second: 4")
    print("    25 + 4 = 29")
    print("    25 - 4 = 21")
    print("    25 * 4 = 100")
    print("    25 / 4 = 6 (rem: 1)")
    print("------------------------------------------------")


def main() -> None:
    print("=== Decimal Operations Calculator (Base 10) ===")
    print_guide()

    while True:
        a_str = input("\nEnter first decimal integer (or 'help'): ").strip()
        if a_str.lower() in ("help", "?"):
            print_guide()
            continue

        b_str = input("Enter second decimal integer (or 'help'): ").strip()
        if b_str.lower() in ("help", "?"):
            print_guide()
            continue

        try:
            a = int(a_str, 10)
            b = int(b_str, 10)

            print("\nResults (Decimal):")
            print(f"  {a_str} + {b_str} = {a + b}")
            print(f"  {a_str} - {b_str} = {a - b}")
            print(f"  {a_str} * {b_str} = {a * b}")

            if b == 0:
                print(f"  {a_str} / {b_str} = Undefined (division by zero)")
            else:
                q = int(a / b)
                r = a % b
                print(f"  {a_str} / {b_str} = {q} (rem: {r})")
        except ValueError:
            print("Invalid decimal input! Pagsulod og sakto nga integer (0-9).")

        again = input("\nDo you want to compute anything else in Decimal? (y/n): ").strip().lower()
        if again not in ("y", "yes", "oo"):
            print("You have exited the Decimal calculator.")
            break


if __name__ == "__main__":
    main()