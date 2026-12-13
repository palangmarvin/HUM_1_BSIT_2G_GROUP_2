HEX_DIGITS = "0123456789ABCDEF"


def to_hex(num: int) -> str:
    if num == 0:
        return "0"
    negative = num < 0
    value = abs(num)
    chars = []
    while value > 0:
        chars.append(HEX_DIGITS[value % 16])
        value //= 16
    if negative:
        chars.append("-")
    return "".join(reversed(chars))


def print_guide() -> None:
    print("\n--- HEXADECIMAL (BASE 16) INSTRUCTIONS & EXAMPLES ---")
    print("Instructions:")
    print("  1. Use digits 0-9 and letters A-F (case-insensitive, e.g., 1a or 1A).")
    print("  2. It performs Addition (+), Subtraction (-), Multiplication (*), and Division (/).")
    print("  3. Type 'help' or '?' at any input prompt to view this guide again.")
    print("Examples:")
    print("  First: 1A, Second: 6")
    print("    1A + 6 = 20")
    print("    1A - 6 = 14")
    print("    1A * 6 = 9C")
    print("    1A / 6 = 4 (rem: 2)")
    print("-----------------------------------------------------")


def main() -> None:
    print("=== Hexadecimal Operations Calculator (Base 16) ===")
    print_guide()

    while True:
        a_str = input("\nEnter first hexadecimal number (or 'help'): ").strip().upper()
        if a_str.lower() in ("HELP", "?"):
            print_guide()
            continue

        b_str = input("Enter second hexadecimal number (or 'help'): ").strip().upper()
        if b_str.lower() in ("HELP", "?"):
            print_guide()
            continue

        try:
            a = int(a_str, 16)
            b = int(b_str, 16)

            print("\nResults (Hexadecimal):")
            print(f"  {a_str} + {b_str} = {to_hex(a + b)}")
            print(f"  {a_str} - {b_str} = {to_hex(a - b)}")
            print(f"  {a_str} * {b_str} = {to_hex(a * b)}")

            if b == 0:
                print(f"  {a_str} / {b_str} = Undefined (division by zero)")
            else:
                q = to_hex(int(a / b))
                r = to_hex(a % b)
                print(f"  {a_str} / {b_str} = {q} (rem: {r})")
        except ValueError:
            print("Invalid hexadecimal input! Use only 0-9 and A-F.")
        again = input("\n do you want to compute something else in Hexadecimal? (y/n): ").strip().lower()
        if again not in ("y", "yes", "oo"):
            print("You have exited the Hexadecimal calculator.")
            break


if __name__ == "__main__":
    main()