#Write a json file representing product details(name,price,quantity) and display the details in tabular form.
import json
products=[]
num=int(input("Enter the numbers of products:"))
for i in range(num):
    name=input("Enter name of the products:")
    price=float(input("Enter price of the products:"))
    quantity=int(input("Enter quantity of products:"))
    print()
    products.append({
        "name":name,
        "price":price,
        "quantity":quantity,
        
    })
    with open("products.json","w") as file:
        json.dump(products,file)
print("json file created")
print()

with open("products.json", "r") as file:
    products = json.load(file)

print("-" * 40)
print(f"{'Name':<15} {'Price':>8} {'Quantity':>10}")
print("-" * 40)

for p in products:
    print(f"{p['name']:<15} {p['price']:>8} {p['quantity']:>10}")

print("-" * 40)