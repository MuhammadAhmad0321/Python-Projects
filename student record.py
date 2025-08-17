# Student Management System

students = []

def add_student():
    student = {}
    student['Name'] = input("Enter student name: ")
    student['Roll No'] = input("Enter roll number: ")
    student['Guardian Name'] = input("Enter guardian name: ")
    student['Address'] = input("Enter address: ")
    student['Class'] = input("Enter class: ")
    student['Phone Number'] = input("Enter phone number: ")
      
    students.append(student)
    print(" Student details added successfully.\n")

def show_students():
    if not students:
        print(" No student records found.\n")
        return

    print("\n List of Students:")
    for i, student in enumerate(students, start=1):
        print(f"\nStudent {i}:")
        for key, value in student.items():
            print(f"  {key}: {value}")
    print()  # blank line

def main():
    while True:
        print("====== Student Management Menu ======")
        print("1. Add New Student")
        print("2. Show All Students")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ")

        if choice == '1':
            add_student()
        elif choice == '2':
            show_students()
        elif choice == '3':
            print(" Exiting the program. Goodbye!")
            break
        else:
            print(" Invalid choice. Please try again.\n")

if __name__ == "__main__":
    main()
