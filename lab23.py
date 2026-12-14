def store_student(filename, name, marks):
    with open(filename, "a") as file:
        file.write(f"{name},{marks}\n")
    print(f"[SUCCESS] Record for '{name}' ({marks} marks) stored successfully.")


def display_and_calculate_average(filename):
    print("\n--- STUDENT MARKS LEDGER ---")
    try:
        with open(filename, "r") as file:
            lines = [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        print("No student records found.")
        return

    if not lines:
        print("No student records found.")
        return

    print(f"{'No.':<5} {'Student Name':<18} {'Marks Obtained'}")
    print("-" * 40)

    marks_list = []
    for index, line in enumerate(lines, start=1):
        name, raw_marks = line.split(",", 1)
        marks = int(raw_marks.strip())
        marks_list.append(marks)
        print(f"{index:<5} {name.strip():<18} {marks}")

    total_students = len(marks_list)
    total_marks = sum(marks_list)
    average = total_marks / total_students

    print("-" * 40)
    print(f"Total Students : {total_students}")
    print(f"Total Marks    : {total_marks}")
    print(f"Class Average  : {average:.2f}")
    print("-" * 40)


FILENAME = "student_marks.txt"

try:
    with open(FILENAME, "r"):
        pass
except FileNotFoundError:
    with open(FILENAME, "w") as file:
        file.write("Aarav,85\n")
        file.write("Diya,92\n")
        file.write("Rohan,78\n")

print("========================================")
print("    STUDENT MARKS FILE HANDLING TOOL")
print("========================================")

while True:
    print("\nSelect an operation:")
    print("1. Display Records & Class Average")
    print("2. Add & Store Student Marks")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ").strip()

    if choice == "1":
        display_and_calculate_average(FILENAME)
    elif choice == "2":
        name = input("Enter Student Name: ").strip()
        marks = int(input("Enter Marks (0-100): "))
        if 0 <= marks <= 100:
            store_student(FILENAME, name, marks)
        else:
            print("[ERROR] Marks must be between 0 and 100.")
    elif choice == "3":
        print("Thank you for using Student Marks Tool. Goodbye!")
        break
    else:
        print("[ERROR] Invalid choice. Please enter a number between 1 and 3.")
