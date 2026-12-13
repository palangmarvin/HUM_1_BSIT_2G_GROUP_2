def to_bin(num: int) -> str:
    if num == 0:
        return "0"
    negative = num < 0
    value = abs(num)
    bits = []
    while value > 0:
        bits.append(str(value % 2))
        value //= 2
    if negative:
        bits.append("-")
    return "".join(reversed(bits))


def print_guide() -> None:
    print("\n--- BINARY (BASE 2) INSTRUCTIONS & EXAMPLES ---")
    print("Instructions:")
    print("  1. Use only the digits 0 and 1 (a negative sign, such as -101, is allowed).")
    print("  2. It performs addition (+), subtraction (-), multiplication (*), and division (/).")
    print(" 3. Type 'help' or '?' at any input prompt to view this guide again.")
    print("Examples:")
    print("  First: 1011, Second: 0110")
    print("    1011 + 0110 = 10001")
    print("    1011 - 0110 = 101")
    print("    1011 * 0110 = 1000010")
    print("    1011 / 0110 = 1 (rem: 101)")
    print("------------------------------------------------")


def main() -> None:
    print("=== Binary Operations Calculator (Base 2) ===")
    print_guide()

    while True:
        a_str = input("\nEnter first binary number (or 'help'): ").strip()
        if a_str.lower() in ("help", "?"):
            print_guide()
            continue

        b_str = input("Enter second binary number (or 'help'): ").strip()
        if b_str.lower() in ("help", "?"):
            print_guide()
            continue

        try:
            a = int(a_str, 2)
            b = int(b_str, 2)

            print("\nResults (Binary):")
            print(f"  {a_str} + {b_str} = {to_bin(a + b)}")
            print(f"  {a_str} - {b_str} = {to_bin(a - b)}")
            print(f"  {a_str} * {b_str} = {to_bin(a * b)}")

            if b == 0:
                print(f"  {a_str} / {b_str} = Undefined (division by zero)")
            else:
                q = to_bin(int(a / b))
                r = to_bin(a % b)
                print(f"  {a_str} / {b_str} = {q} (rem: {r})")
        except ValueError:
            print("Invalid binary input! Use only the digits 0 and 1.")

        again = input("\nDo you want to compute anything else in Binary? (y/n): ").strip().lower()
        if again not in ("y", "yes", "oo"):
            print("You have exited the Binary calculator.")
            break


if __name__ == "__main__":
    main()