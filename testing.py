print("Add customer\n")
customer=input("Enter your customer :")
menu = {
    "ugali":1000,
    "wali": 2000,
    "ndizi": 3000,
    "chai":500
 }
customers = []
customers.append(customer)
for index, mteja in customers:
    print(f"{index}:{mteja}") 
