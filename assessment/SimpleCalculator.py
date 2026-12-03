number1 = int(input("Enter a number"))
number2 = int(input("Enter a number"))
sign = input("Enter an operator")

if sign == "+":
	result = number1 + number2
		print(result)
elif sign == "-":
	result = number1 - number2
		print(result)
elif sign == "*":
	result = number1 * number2
		print(result)
elif sign == "/":
	if number2 != 0:
		result = number1 / number2
		print(result)
	else:
		print("Cannot divide by zero")