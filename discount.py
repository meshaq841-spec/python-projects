def final_price(price, percent):
    return price * (1 - percent / 100)
price = int(input("Price: "))
percent = int(input("Discount percent: "))
result = final_price(price, percent)
report = f"Price: {price}\nDiscount: {percent}%\nFinal: {result}"
with open("discount.txt", "w") as file:
    file.write(report)
print(report)
