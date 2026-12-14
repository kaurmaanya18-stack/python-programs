def load_students(filename):
    with open(filename, "r") as file:
        lines = [line.strip() for line in file if line.strip()]

    if not lines:
        return []

    headers = [h.strip() for h in lines[0].split(",")]
    rows = []
    for line in lines[1:]:
        values = [v.strip() for v in line.split(",")]
        rows.append(dict(zip(headers, values)))
    return rows


def read_all_students(filename):
    print("\n--- ALL ENROLLED STUDENTS ---")
    try:
        rows = load_students(filename)
    except FileNotFoundError:
        print("CSV data file not found.")
        return

    print(f"{'Roll No':<10} {'Name':<14} {'Subject':<12} {'Marks'}")
    print("-" * 44)
    for row in rows:
        print(
            f"{row['RollNo']:<10} {row['Name']:<14} "
            f"{row['Subject']:<12} {row['Marks']}"
        )
    print("-" * 44)
    print(f"Total Records: {len(rows)}")


def filter_students_above_threshold(filename, threshold=50):
    print(f"\n--- STUDENTS WITH MARKS > {threshold} ---")
    try:
        rows = load_students(filename)
    except FileNotFoundError:
        print("CSV data file not found.")
        return

    qualified = [row for row in rows if int(row["Marks"]) > threshold]

    print(f"{'Roll No':<10} {'Name':<14} {'Subject':<12} {'Marks'}")
    print("-" * 44)
    for row in qualified:
        print(
            f"{row['RollNo']:<10} {row['Name']:<14} "
            f"{row['Subject']:<12} {row['Marks']}"
        )
    print("-" * 44)
    print(f"Qualified Students Count: {len(qualified)}")


FILENAME = "students_data.csv"

try:
    with open(FILENAME, "r"):
        pass
except FileNotFoundError:
    with open(FILENAME, "w") as file:
        file.write("RollNo,Name,Subject,Marks\n")
        file.write("101,Aman,Python,85\n")
        file.write("102,Diya,Python,92\n")
        file.write("103,Karan,Python,45\n")
        file.write("104,Neha,Python,78\n")
        file.write("105,Rohit,Python,38\n")
        file.write("106,Pooja,Python,63\n")

print("========================================")
print("    STUDENT RESULT ANALYSIS SYSTEM")
print("========================================")

while True:
    print("\nSelect an operation:")
    print("1. Display All Students from CSV")
    print("2. Filter Students (Marks > 50)")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ").strip()

    if choice == "1":
        read_all_students(FILENAME)
    elif choice == "2":
        filter_students_above_threshold(FILENAME)
    elif choice == "3":
        print("Thank you for using Student Result Analysis System. Goodbye!")
        break
    else:
        print("[ERROR] Invalid choice. Please enter a number between 1 and 3.")
