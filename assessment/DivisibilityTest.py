number = int(input("Enter a number"))
if number % 3 == 0 and number % 5 == 0:
	print("Divisible by both")
elif number % 3 == 0:
	print("Divisible by 3")
elif number % 5 == 0:
	print("Divisible by 5")
else:
	print("Not divisible by 3 or 5")