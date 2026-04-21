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

