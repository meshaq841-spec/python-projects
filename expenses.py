expenses = []
amount = 1

while amount != 0:
    amount = int(input("Amount: "))
    if amount != 0:
        expenses.append(amount)

total = sum(expenses)
highest = max(expenses)
lowest = min(expenses)
report = f"Total: {total}\nHighest: {highest}\nLowest: {lowest}"

with open("expenses.txt", "w") as file:
    file.write(report)

print(report)
