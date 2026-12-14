import os


def write_notes(filename, content):
    with open(filename, "w") as file:
        file.write(content)
    print(f"[SUCCESS] Notes successfully saved to '{filename}'.")


def read_notes(filename):
    if not os.path.exists(filename):
        return f"[INFO] No notes file found ('{filename}' does not exist yet)."
    with open(filename, "r") as file:
        return file.read()


FILENAME = "notes.txt"

print("========================================")
print("    STUDENT NOTES MANAGEMENT SYSTEM")
print("========================================")

while True:
    print("\nSelect an operation:")
    print("1. Write / Save Notes")
    print("2. View Saved Notes")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ").strip()

    if choice == "1":
        notes = input("Enter notes to save: ")
        write_notes(FILENAME, notes)
    elif choice == "2":
        print(f"\n--- Notes Content ({FILENAME}) ---")
        print(read_notes(FILENAME))
    elif choice == "3":
        print("Thank you for using the Notes Management System. Goodbye!")
        break
    else:
        print("[ERROR] Invalid choice. Please enter a number between 1 and 3.")
