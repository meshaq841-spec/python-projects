grades = []
grade = 0

while grade != -1:
    grade = int(input("Grade: "))
    if grade != -1:
        grades.append(grade)

average = sum(grades) / len(grades)
highest = max(grades)
lowest = min(grades)
report = f"Average: {average}\nHighest: {highest}\nLowest: {lowest}"

with open("grades.txt", "w") as file:
    file.write(report)

print(report)
