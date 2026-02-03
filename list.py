numbers=[]
print("Enter 3 numbers:")
for i in range(3):
        num = int(input("Enter a number: "))
        numbers.append(num)

name= input("enter your name: ")
numbers.append(name)
print("\nThe list is:")
print(numbers)

print("\nFirst element:", numbers[0])
print("Last element:", numbers[-1])


