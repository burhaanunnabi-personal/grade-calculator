# grades.py
# A program to calculate student grades

def calculate_grade(marks):
    """
    Takes marks (0-100) and returns a grade.
    Like a school report card system.
    """
    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100")
    
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 40:
        return "D"
    else:
        return "F"


def get_result(name, marks):
    """
    Takes a student name and their marks.
    Returns a full result statement.
    """
    grade = calculate_grade(marks)
    #shows grade
    if grade == "F":
        status = "FAIL"
    else:
        status = "PASS"
    
    return f"{name} scored {marks}/100 → Grade: {grade} → {status}"

def find_topper(students):
    """
    Takes a list like:
    [("Arjun", 85), ("Priya", 92), ("Rahul", 78)]
    
    Returns the name and marks of the student with highest marks.
    """
    if not students:
        raise ValueError("Student list cannot be empty")
    
    topper = max(students, key=lambda student: student[1])
    return f"Topper: {topper[0]} with {topper[1]}/100"