def get_document_statistics(filename):
    try:
        with open(filename, "r") as file:
            lines = file.readlines()
    except FileNotFoundError:
        return 0, 0, 0

    line_count = len(lines)
    word_count = sum(len(line.split()) for line in lines)
    char_count = sum(len(line) for line in lines)
    return line_count, word_count, char_count


def display_document(filename):
    print(f"\n--- Document Preview ({filename}) ---")
    try:
        with open(filename, "r") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print("Document file not found.")
        return

    for index, line in enumerate(lines, start=1):
        print(f"{index} | {line.rstrip()}")


FILENAME = "document.txt"

try:
    with open(FILENAME, "r"):
        pass
except FileNotFoundError:
    with open(FILENAME, "w") as file:
        file.write("Artificial intelligence is transforming modern industries.\n")
        file.write("Python provides powerful libraries for text processing and data analysis.\n")
        file.write("Developers use file handling to store and retrieve persistent records.\n")
        file.write("Modular programming ensures code is clean, reusable, and easy to maintain.\n")

print("========================================")
print("      DOCUMENT STATISTICS ANALYZER")
print("========================================")

while True:
    print("\nSelect an operation:")
    print("1. Calculate Document Statistics")
    print("2. Display Document Content")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ").strip()

    if choice == "1":
        lines, words, chars = get_document_statistics(FILENAME)
        print("\n--- DOCUMENT REPORT ---")
        print(f"Target File      : {FILENAME}")
        print(f"Total Lines      : {lines}")
        print(f"Total Words      : {words}")
        print(f"Total Characters : {chars}")
        print("----------------------------------------")
    elif choice == "2":
        display_document(FILENAME)
    elif choice == "3":
        print("Thank you for using Document Statistics Analyzer. Goodbye!")
        break
    else:
        print("[ERROR] Invalid choice. Please enter a number between 1 and 3.")
