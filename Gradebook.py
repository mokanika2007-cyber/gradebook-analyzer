import csv
import statistics
def welcome():
    print("\n===== 🎓 Gradebook Analyzer 🎓 =====")
    print("1. Manual Data Entry")
    print("2. Load Data from CSV File")
    print("3. Exit")

def manual_input():
    marks = {}
    n = int(input("\nEnter number of students: "))
    for _ in range(n):
        name = input("Enter student name: ")
        score = float(input("Enter marks: "))
        marks[name] = score
    return marks

def csv_input():
    marks = {}
    file = input("Enter CSV filename (example: data.csv): ")
    try:
        with open(file, 'r') as f:
            reader = csv.reader(f)
            for row in reader:
                if row:  
                    name, score = row[0], float(row[1])
                    marks[name] = score
        print("\nCSV Loaded Successfully!")
    except FileNotFoundError:
        print("❌ Error: File not found.")
    return marks
def calculate_average(marks_dict):
    return sum(marks_dict.values()) / len(marks_dict)

def calculate_median(marks_dict):
    return statistics.median(list(marks_dict.values()))

def find_max_score(marks_dict):
    return max(marks_dict.values())

def find_min_score(marks_dict):
    return min(marks_dict.values())

def assign_grades(marks_dict):
    grades = {}
    for name, score in marks_dict.items():
        if score >= 90: grade = 'A'
        elif score >= 80: grade = 'B'
        elif score >= 70: grade = 'C'
        elif score >= 60: grade = 'D'
        else: grade = 'F'
        grades[name] = grade
    return grades

def grade_distribution(grades_dict):
    distribution = {'A':0,'B':0,'C':0,'D':0,'F':0}
    for grade in grades_dict.values():
        distribution[grade] += 1
    return distribution

def pass_fail_filter(marks_dict):
    passed_students = [name for name, score in marks_dict.items() if score >= 40]
    failed_students = [name for name, score in marks_dict.items() if score < 40]
    return passed_students, failed_students

def print_report(marks, grades):
    print("\n=========== 📊 Results Table 📊 ===========")
    print("{:<15} {:<10} {:<5}".format("Name", "Marks", "Grade"))
    print("-------------------------------------------")
    for name in marks:
        print("{:<15} {:<10} {:<5}".format(name, marks[name], grades[name]))

def main():
    while True:
        welcome()
        choice = input("Choose Option (1-3): ")

        if choice == '1':
            marks = manual_input()
        elif choice == '2':
            marks = csv_input()
            if not marks:
                continue
        elif choice == '3':
            print("\n Exiting Gradebook Analyzer. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")
            continue

      
        print("\n-----  Statistical Summary  -----")
        print(f"Average Score: {calculate_average(marks):.2f}")
        print(f"Median Score: {calculate_median(marks):.2f}")
        print(f"Highest Score: {find_max_score(marks)}")
        print(f"Lowest Score: {find_min_score(marks)}")

        
        grades = assign_grades(marks)
        print("\n-----  Grade Distribution -----")
        for grade, count in grade_distribution(grades).items():
            print(f"{grade}: {count}")

        passed, failed = pass_fail_filter(marks)
        print("\n👍 Passed Students:", passed)
        print("👎 Failed Students:", failed)

       
        print_report(marks, grades)

        input("\nPress Enter to continue...")


main()
