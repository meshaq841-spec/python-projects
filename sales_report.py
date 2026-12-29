sales = [120, 250, 180, 300]
total = sum(sales)
count = len(sales)
average = total / count
highest = max(sales)
report = f"Total: {total}\nAverage: {average}\nHighest: {highest}"

with open("report.txt", "w") as file:
    file.write(report)

print(report)
