print("Доброго дня")
print("Програма перевіряє всі натуральні числа в діапазоні від 1 до введеного Вами числа і визначає чи є вони простими, чи ні \n")

num = int(input("Enter num: "))

for i in range(1, num + 1):
	if i > 1:
		for y in range(2, num + 1):
			if i%y == 0:
				print(i, "ne proste")
				break
		else:
			print(y, "Proste")			
