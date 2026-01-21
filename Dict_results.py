import os

os.makedirs("results", exist_ok=True)

def get_grade(score):
    if score >= 70:
        return "A", 5
    elif score >= 60:
        return "B", 4
    elif score >= 50:
        return "C", 3
    elif score >= 45:
        return "D", 2
    elif score >= 40:
        return "E", 1
    else:
        return "F", 0

name = input("Enter student name: ").strip()
mat_no = input("Enter matric number: ").strip()

num_courses = int(input("Enter number of courses: "))

courses = []
total_credit = 0
total_points = 0

for i in range(num_courses):
    print(f"\nCourse {i+1}")
    course_name = input("Course name: ")
    score = float(input("Score: "))
    credit_load = int(input("Credit load: "))

    grade, grade_point = get_grade(score)

    courses.append((course_name, score, credit_load, grade))

    total_credit += credit_load
    total_points += grade_point * credit_load

gpa = total_points / total_credit if total_credit != 0 else 0

report = f"STUDENT RESULT REPORT\n"
report += f"Name: {name}\n"
report += f"Matric Number: {mat_no}\n"
report += "-" * 40 + "\n"
report += f"{'Course':15}{'Score':10}{'Credit':10}{'Grade'}\n"
report += "-" * 40 + "\n"

for course in courses:
    report += f"{course[0]:15}{course[1]:10}{course[2]:10}{course[3]}\n"

report += "-" * 40 + "\n"
report += f"Total Credit Load: {total_credit}\n"
report += f"GPA: {gpa:.2f}\n"

filename = f"results/{name.replace(' ', '_')}.txt"
with open(filename, "w") as file:
    file.write(report)

print(f"\nResult saved successfully as {filename}")
