def search_keyword(filename, keyword):
    print(f"\n--- Search Results for '{keyword}' ---")
    target = keyword.lower()
    total_occurrences = 0

    try:
        with open(filename, "r") as file:
            for line_no, line in enumerate(file, start=1):
                clean_line = line.rstrip()
                lower_line = clean_line.lower()
                if target and target in lower_line:
                    count = lower_line.count(target)
                    total_occurrences += count
                    label = "match" if count == 1 else "matches"
                    print(f"Line {line_no} ({count} {label}): {clean_line}")
    except FileNotFoundError:
        print("Report file not found.")
        return

    if total_occurrences == 0:
        print(f"No occurrences of '{keyword}' found.")
    else:
        print(f"\n[FOUND] Total occurrences of '{keyword}': {total_occurrences}")


def display_document(filename):
    print(f"\n--- Full Report Document ({filename}) ---")
    try:
        with open(filename, "r") as file:
            for line_no, line in enumerate(file, start=1):
                print(f"{line_no} | {line.rstrip()}")
    except FileNotFoundError:
        print("Report file not found.")


FILENAME = "report.txt"

try:
    with open(FILENAME, "r"):
        pass
except FileNotFoundError:
    with open(FILENAME, "w") as file:
        file.write("Annual Technology and AI Progress Report.\n")
        file.write("The adoption of Artificial Intelligence accelerated across business units.\n")
        file.write("AI algorithms improved diagnostic accuracy in healthcare operations.\n")
        file.write("Data engineering pipelines were upgraded to support real-time data streaming.\n")
        file.write("The company plans further investments in AI research and machine learning.\n")

print("========================================")
print("        KEYWORD SEARCH UTILITY")
print("========================================")

while True:
    print("\nSelect an operation:")
    print("1. Search Keyword in Document")
    print("2. View Full Document")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ").strip()

    if choice == "1":
        keyword = input("Enter keyword to search: ").strip()
        search_keyword(FILENAME, keyword)
    elif choice == "2":
        display_document(FILENAME)
    elif choice == "3":
        print("Thank you for using Keyword Search Utility. Goodbye!")
        break
    else:
        print("[ERROR] Invalid choice. Please enter a number between 1 and 3.")
