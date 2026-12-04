
students = []

# Number of students
total_students = int(input("Enter number of students: "))

if total_students <= 0:
    print("কোনো শিক্ষার্থী নেই")

else:
    # Take student information
    for i in range(total_students):
        print(f"\nStudent {i + 1}")

        name = input("Enter student name: ")

        # Validate marks
        while True:
            marks = int(input("Enter marks (0-100): "))

            if 0 <= marks <= 100:
                break
            else:
                print("Invalid marks! Enter marks between 0 and 100.")

        # Calculate grade and GPA
        if marks >= 80:
            grade = "A+"
            gpa = 5.0
        elif marks >= 70:
            grade = "A"
            gpa = 4.0
        elif marks >= 60:
            grade = "A-"
            gpa = 3.5
        elif marks >= 50:
            grade = "B"
            gpa = 3.0
        elif marks >= 40:
            grade = "C"
            gpa = 2.0
        elif marks >= 33:
            grade = "D"
            gpa = 1.0
        else:
            grade = "F"
            gpa = 0.0

        # Store student information
        students.append({
            "name": name,
            "marks": marks,
            "grade": grade,
            "gpa": gpa
        })

    # Display individual results
    print("\n========== STUDENT RESULTS ==========")

    for student in students:
        print(f"Name: {student['name']}")
        print(f"Marks: {student['marks']}")
        print(f"Grade: {student['grade']}")
        print(f"GPA: {student['gpa']}")
        print("-------------------------------------")

    # Calculate summary
    total_marks = sum(student["marks"] for student in students)
    average = total_marks / total_students

    highest_student = max(students, key=lambda student: student["marks"])
    lowest_student = min(students, key=lambda student: student["marks"])

    pass_count = sum(1 for student in students if student["marks"] >= 33)
    fail_count = total_students - pass_count
    a_plus_count = sum(1 for student in students if student["grade"] == "A+")

    # Display summary
    print("\n-------- CLASS SUMMARY --------")
    print(f"Total Students: {total_students}")
    print(f"Average Marks: {average:.2f}")
    print(f"Highest Scorer: {highest_student['name']} ({highest_student['marks']})")
    print(f"Lowest Scorer: {lowest_student['name']} ({lowest_student['marks']})")
    print(f"Passed: {pass_count}")
    print(f"Failed: {fail_count}")
    print(f"A+ Students: {a_plus_count}")
