def append_entry(filename, entry):
    with open(filename, "a") as file:
        file.write(entry + "\n")
    print(f"[SUCCESS] New entry logged to '{filename}'.")


def display_log(filename):
    print("\n--- DAILY LOG BOOK ---")
    try:
        with open(filename, "r") as file:
            entries = [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        print("No log entries found.")
        print("\nTotal Logged Entries: 0")
        return

    for index, entry in enumerate(entries, start=1):
        print(f"[{index:02d}] {entry}")

    print(f"\nTotal Logged Entries: {len(entries)}")


FILENAME = "daily_log.txt"

try:
    with open(FILENAME, "r"):
        pass
except FileNotFoundError:
    with open(FILENAME, "w") as file:
        file.write("09:00 AM - System server startup verified.\n")
        file.write("10:30 AM - Morning attendance synchronized.\n")

print("========================================")
print("          OFFICE DAILY LOG BOOK")
print("========================================")

while True:
    print("\nSelect an operation:")
    print("1. Add Log Entry")
    print("2. Display Complete Log")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ").strip()

    if choice == "1":
        entry = input("Enter log entry: ").strip()
        append_entry(FILENAME, entry)
    elif choice == "2":
        display_log(FILENAME)
    elif choice == "3":
        print("Thank you for using the Daily Log Book. Goodbye!")
        break
    else:
        print("[ERROR] Invalid choice. Please enter a number between 1 and 3.")
