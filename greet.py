import sys


def greet(name: str = "world") -> str:
    return f"Hello, {name}!"


def main() -> None:
    name = sys.argv[1].strip() if len(sys.argv) > 1 else ""
    print(greet(name or "world"))


if __name__ == "__main__":
    main()
