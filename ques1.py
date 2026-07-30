students = {
    "Suhaib": {"Python": 90, "Mathematics": 85, "AI": 95},
    "Khan": {"Python": 40, "Mathematics": 55, "AI": 60},
    "Sam": {"Python": 75, "Mathematics": 80, "AI": 70},
    "Kavin": {"Python": 30, "Mathematics": 45, "AI": 35}
}

results = {}

for name, marks in students.items():
    total = sum(marks.values())
    percentage = total / 3

    if percentage >= 90:
        grade = "A"
    elif percentage >= 80:
        grade = "B"
    elif percentage >= 70:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "F"

    results[name] = {
        "Total": total,
        "Percentage": percentage,
        "Grade": grade
    }

print("Student Results:")
for name, data in results.items():
    print(name, data)

topper = max(results, key=lambda x: results[x]["Percentage"])
print("\nClass Topper:", topper)

print("\nFailed Students:")
for name, marks in students.items():
    if any(mark < 50 for mark in marks.values()):
        print(name)

print("\nStudents Sorted by Percentage:")
sorted_students = sorted(results.items(), key=lambda x: x[1]["Percentage"], reverse=True)
for name, data in sorted_students:
    print(name, "-", data["Percentage"])
