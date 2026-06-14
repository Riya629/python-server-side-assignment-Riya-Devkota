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
