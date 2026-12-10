# Mini Project: Student Marks Analysis
# From Data Science course, Lecture 5: Python for Data Science (Dr. Munawwar Iqbal, QAU).
# Calculates the average of student marks and assigns a grade.

def analyze_marks(marks):
    avg = sum(marks) / len(marks)
    if avg >= 80:
        grade = 'A'
    elif avg >= 60:
        grade = 'B'
    else:
        grade = 'C'
    return avg, grade


marks = [78, 85, 91, 74]
print(analyze_marks(marks))
