number = int(input("Enter a number"))
number2 = int(input("Enter a number"))
number3 = int(input("Enter a number"))

if number == number2 and number2 == number3:
	print("All numbers are equal")

elif number >= number2 and number >= number3:
	print(number)

elif number2 > number and number2 > number3:
	print(number2)
else:
	print("the largest number is", number3)