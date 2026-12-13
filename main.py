import binary_ops
import decimal_ops
import hexadecimal_ops
import octal_ops


def main() -> None:
    menu = {
        "1": ("Binary Operations (Base 2)", binary_ops.main),
        "2": ("Octal Operations (Base 8)", octal_ops.main),
        "3": ("Decimal Operations (Base 10)", decimal_ops.main),
        "4": ("Hexadecimal Operations (Base 16)", hexadecimal_ops.main),
    }

    while True:
        print("\n==========================================")
        print("          HUM 1 BSIT 2G GROUP 2             ")
        print("   NUMBER SYSTEM OPERATIONS - MAIN MENU     ")
        print("============================================")
        for key, (label, _) in menu.items():
            print(f"  [{key}] {label}")
        print("  [5] Exit")

        choice = input("\nSelect the number system (1-5): ").strip()

        if choice == "5":
            print("Thank you! The program has been released..")
            break

        selected = menu.get(choice)
        if selected is None:
            print("Invalid selection! Please choose from 1 to 5.")
            continue

        _, runner = selected
        runner()


if __name__ == "__main__":
    main()