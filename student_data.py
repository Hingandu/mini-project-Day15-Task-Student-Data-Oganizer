#we start with a condition statement

def calculate_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "F"

students = [
    {"name": "Emmanuel", "age": 20, "marks": 92},
    {"name": "Hing'andu", "age": 21, "marks": 78},
    {"name": "Rocky", "age": 19, "marks": 64},
    {"name": "Justina", "age": 20, "marks": 85},
    {"name": "Blessed", "age": 22, "marks": 58}
]

# Here we add grade for each student
for s in students:
    s["grade"] = calculate_grade(s["marks"])

# Now here we finalise by Printing formatted report
print("=== Student Report ===\n")
for s in students:
    print(f"{s['name']}: Age {s['age']}, Marks {s['marks']} – Grade: {s['grade']}")
