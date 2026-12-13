
# Student Grade Calculator

def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


# Input student details
name = input("Enter student name: ")

num_subjects = int(input("Enter number of subjects: "))

total_marks = 0

for i in range(1, num_subjects + 1):
    marks = float(input(f"Enter marks for Subject {i}: "))
    total_marks += marks

# Calculations
percentage = total_marks / num_subjects
grade = calculate_grade(percentage)

# Output
print("\n----- Student Report -----")
print(f"Student Name : {name}")
print(f"Total Marks  : {total_marks:.2f}")
print(f"Percentage   : {percentage:.2f}%")
print(f"Grade        : {grade}")