names = ["Meena", "Arun", "Kiran", "Sara"]

marks = [82, 45, 65, 38]

attendance = [90, 68, 80, 60]

lab_scores = [88, 42, 40, 35]

print("STUDENT ACADEMIC RISK REPORT")

for i in range(len(names)):

    risks = []

    if marks[i] < 50:
        risks.append("Low marks")

    if attendance[i] < 75:
        risks.append("Low attendance")

    if lab_scores[i] < 50:
        risks.append("Low lab score")

    if len(risks) >= 2:
        category = "High Risk"

    elif len(risks) == 1:
        category = "Moderate Risk"

    else:
        category = "Low Risk"

    print(names[i], ":", category)

    if len(risks) > 0:
        print(" Factors:", ", ".join(risks))
