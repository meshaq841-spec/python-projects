products = ["phone", "watch", "lap top", "camera"]
search = input("Search: ")

if search in products:
    print("Found")
    position = products.index(search)
    print(position)
else:
    print("Not found")
