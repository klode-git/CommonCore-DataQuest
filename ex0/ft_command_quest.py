import sys

def main() -> None:
    print("=== Command Quest ===")

    args = sys.argv

    print(f"Programm name: {args[0]}")

    arg_count = len(args) - 1

    if arg_count == 0:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {arg_count}")

    for i in range(1, len(args)):
        print(f"Argument {i}: {args[i]}")

    print(f"Total arguments: {len(args)}")

if __name__ == "__main__":
    main()