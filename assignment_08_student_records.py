students = []

while True:
    print("================================")
    print("   STUDENT RECORD SYSTEM MENU")
    print("================================")
    print("1. Add student")
    print("2. Display all students")
    print("3. Calculate average score")
    print("4. Quit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        name = input("Student name: ")
        student_id = int(input("Student ID: "))
        num_scores = int(input("How many scores? "))

        scores = []
        for i in range(1, num_scores + 1):
            score = float(input(f"Enter score {i}: "))
            scores.append(score)

        student = {
            "name": name,
            "id": student_id,
            "scores": scores
        }
        students.append(student)
        print(f'Student "{name}" added successfully.')

    elif choice == "2":
        if len(students) == 0:
            print("No students have been added yet.")
        else:
            print("-" * 50)
            print(f"{'Name':<15}{'ID':<12}{'Scores':<15}{'Average'}")
            print("-" * 50)

            for student in students:
                score_list = []
                for s in student["scores"]:
                    if s.is_integer():
                        score_list.append(str(int(s)))
                    else:
                        score_list.append(str(s))
                scores_str = ", ".join(score_list)

                total = 0
                for s in student["scores"]:
                    total = total + s
                avg = round(total / len(student["scores"]), 2) if len(student["scores"]) > 0 else 0.0

                print(f"{student['name']:<15}{student['id']:<12}{scores_str:<15}{avg}")

            print("-" * 50)

    elif choice == "3":
        search_id = int(input("Enter student ID: "))
        found = False
        for student in students:
            if student["id"] == search_id:
                found = True
                total = 0
                for s in student["scores"]:
                    total = total + s
                avg = round(total / len(student["scores"]), 2) if len(student["scores"]) > 0 else 0.0
                print(f"{student['name']}'s average score: {avg}")
                break
        if not found:
            print("Error: Student ID not found.")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Error: Invalid choice. Please select 1-4.")

    print()
