words = input("Enter a sentence")
counter = 0
for word in words:
	if word == "a" or word == "e" or word == "i" or word == "o" or word == "u":
	counter = counter + 1
print(counter)
