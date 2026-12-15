import os

# Running-late excuse, first draft: zero dignity lands harder than my dignity.
ENTRY = "Sorry I'm late: my cat fell asleep on my clean shirt, forcing a high-stakes hostage negotiation involving tuna, a lint roller, and zero dignity."


def main():
    """Write the entry where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
