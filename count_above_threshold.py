# Mini Project: Count Values Above a Threshold
# From Data Science course, Lecture 5: Python for Data Science (Dr. Munawwar Iqbal, QAU).
# Counts how many values in a list are above a given threshold.

def count_above(values, threshold):
    count = 0
    for value in values:
        if value > threshold:
            count += 1
    return count


temps = [28, 31, 35, 29, 37]
print(count_above(temps, 30))
