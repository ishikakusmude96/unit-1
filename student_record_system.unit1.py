students = {}

def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"

def add_student():
    print("\\n--- Add Student ---")
    roll = input("Enter roll number: ").strip()
    if not roll:
        print("Roll number cannot be empty.")
        return
    if roll in students:
        print("A student with this roll number already exists.")
        return

    name = input("Enter student name: ").strip()
    department = input("Enter department: ").strip()
    semester = input("Enter semester: ").strip()

    try:
        marks_text = input("Enter marks separated by spaces: ").split()
        marks = [float(value) for value in marks_text]
        if not marks or any(mark < 0 or mark > 100 for mark in marks):
            print("Enter at least one mark, each between 0 and 100.")
            return
    except ValueError:
        print("Invalid marks. Please enter numbers only.")
        return

    attendance = input("Enter attendance percentage: ").strip()
    try:
        attendance = float(attendance)
        if attendance < 0 or attendance > 100:
            print("Attendance must be between 0 and 100.")
            return
    except ValueError:
        print("Invalid attendance.")
        return

    average = sum(marks) / len(marks)
    grade = calculate_grade(average)

    students[roll] = {
        "name": name,
        "department": department,
        "semester": semester,
        "marks": marks,
        "attendance": attendance,
        "average": average,
        "grade": grade
    }
    print("Student record added successfully.")

def display_students():
    print("\\n--- Student Records ---")
    if not students:
        print("No student records found.")
        return
    for roll, details in students.items():
        print(f"Roll No: {roll} | Name: {details['name']}")
        print(f"Department: {details['department']} | Semester: {details['semester']}")
        print(f"Marks: {details['marks']} | Attendance: {details['attendance']:.1f}%")
        print(f"Average: {details['average']:.2f} | Grade: {details['grade']}")
        print("-" * 55)

def search_student():
    roll = input("Enter roll number to search: ").strip()
    if roll in students:
        details = students[roll]
        print(f"Name: {details['name']}")
        print(f"Department: {details['department']}")
        print(f"Semester: {details['semester']}")
        print(f"Marks: {details['marks']}")
        print(f"Attendance: {details['attendance']:.1f}%")
        print(f"Average: {details['average']:.2f}")
        print(f"Grade: {details['grade']}")
    else:
        print("Student record not found.")

def show_average():
    if not students:
        print("No records available.")
        return
    overall = sum(s["average"] for s in students.values()) / len(students)
    print(f"Average of all students: {overall:.2f}")

def main():
    while True:
        print("\\n===== STUDENT RECORD & ACADEMIC MANAGEMENT SYSTEM =====")
        print("1. Add student")
        print("2. Display all students")
        print("3. Search student")
        print("4. Calculate overall average")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            show_average()
        elif choice == "5":
            print("Thank you for using the system.")
            break
        else:
            print("Invalid choice. Please select 1 to 5.")

if __name__ == "__main__":
    main()
