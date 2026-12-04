numbers = [12, 45, 7, 89, 23, 56]

big = numbers[0]

for number in numbers:
	if number > big:
		big = number
print(big)