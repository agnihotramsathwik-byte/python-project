names = ["Asha", "Bala", "Charan", "Divya"]

subjects = ["Python", "Maths", "English"]

marks = [
    [85, 78, 90],
    [45, 55, 60],
    [92, 88, 84],
    [38, 42, 50]
]

student_averages = []

for row in marks:
    student_averages.append(sum(row) / len(row))

top_index = student_averages.index(max(student_averages))

print("STUDENT AVERAGES")

for i in range(len(names)):
    print(names[i], ":", round(student_averages[i], 2))

print("\nSUBJECT AVERAGES")

for column in range(len(subjects)):
    total = 0

    for row in marks:
        total += row[column]

    average = total / len(marks)

    print(subjects[column], ":", round(average, 2))

    if average < 50:
        print(" Low average subject")

print("\nTop performer:", names[top_index])
