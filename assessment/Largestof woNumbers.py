value = int(input("Enter first number: "))
number = int(input("Enter another number: "))

if value > number:
    print("The largest number is", value)
elif value == number:
    print("Both numbers are equal")
else:
    print("The largest number is", number)