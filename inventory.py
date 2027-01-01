product = {"name": "phone", "price": 500, "stock": 20}
action = input("action (sell/buy): ")
quantity = int(input("Quantity: "))
if action == "sell" and product["stock"] >= quantity:
    product["stock"] = product["stock"] - quantity
elif action == "buy":
    product["stock"] = product["stock"] + quantity
else:
    print("Not enough stock or wrong action")
report = f"Product: {product['name']}\nStock: {product['stock']}"
with open("stock.txt", "w") as file:
    file.write(report)
print(report)
