"""Simple script that greets based on the provided name."""

def main() -> None:
    """Prompt for a name and print a corresponding message."""
    name = input("What is your name? ")
    if name == "BORIS":
        print("Go to heaven")
    else:
        print("Go to hell")


if __name__ == "__main__":
    main()
