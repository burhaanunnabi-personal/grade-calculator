# test_grades.py
# These are our quality checks — like a factory inspection

import pytest
from grades import calculate_grade, get_result

# --- Testing calculate_grade ---

def test_grade_A():
    # Student scored 95 — should get A
    assert calculate_grade(95) == "A"
    assert calculate_grade(90) == "A"   # exactly 90 is also A

def test_grade_B():
    assert calculate_grade(80) == "B"
    assert calculate_grade(75) == "B"   # exactly 75 is also B

def test_grade_C():
    assert calculate_grade(65) == "C"
    assert calculate_grade(60) == "C"

def test_grade_D():
    assert calculate_grade(50) == "D"
    assert calculate_grade(40) == "D"

def test_grade_F():
    # Student scored below 40 — FAIL
    assert calculate_grade(39) == "F"
    assert calculate_grade(0) == "F"

def test_invalid_marks():
    # Marks can't be 150 or -5 — should throw an error
    with pytest.raises(ValueError):
        calculate_grade(150)
    with pytest.raises(ValueError):
        calculate_grade(-5)

# --- Testing get_result ---

def test_get_result_pass():
    result = get_result("Arjun", 85)
    assert "Arjun" in result
    assert "85" in result
    assert "PASS" in result

def test_get_result_fail():
    result = get_result("Priya", 30)
    assert "Priya" in result
    assert "FAIL" in result

    # --- Testing find_topper ---
from grades import find_topper

def test_find_topper():
    students = [("Arjun", 85), ("Priya", 92), ("Rahul", 78)]
    result = find_topper(students)
    assert "Priya" in result   # Priya has highest marks
    assert "92" in result

def test_topper_single_student():
    students = [("Vikram", 70)]
    result = find_topper(students)
    assert "Vikram" in result

def test_empty_list():
    with pytest.raises(ValueError):
        find_topper([])