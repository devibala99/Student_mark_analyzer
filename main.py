def student_marks_analyzer():

    students = {}

    try:
        n = int(input("Enter number of students: "))
    except ValueError:
        print("❌ Invalid number. Exiting.")
        return
    
    for i in range(n):
        name = input(f"Enter name of student {i+1}: ").strip()

        try:
            marks = int(input(f"Enter marks for {name}: "))
            if not 0 <= marks <= 100:
                raise ValueError
        except ValueError:
            print("❌ Invalid marks. Provide value between 0–100.")
            return 
        
        students[name] = marks
    
    if not students: 
        print("⚠ No student data available")
        return
    
    # Stats
    total = sum(students.values())
    average = total / len(students)

    highest = max(students, key=students.get)
    lowest = min(students, key=students.get)

    ascending = sorted(students.items(), key=lambda x: x[1])
    descending = sorted(students.items(), key=lambda x: x[1], reverse=True)

    print("\n------ STUDENT MARKS SUMMARY ------")
    print(f"Average Marks: {average:.2f}")
    print(f"Top Performer : {highest} → {students[highest]}")
    print(f"Lowest Score  : {lowest} → {students[lowest]}")

    print("\n📊 Sorted (Ascending):")
    for name, marks in ascending:
        print(f"{name}: {marks}")

    print("\n📈 Sorted (Descending):")
    for name, marks in descending:
        print(f"{name}: {marks}")


# Run Program
if __name__ == "__main__":
    student_marks_analyzer()
