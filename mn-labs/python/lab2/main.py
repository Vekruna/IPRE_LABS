x = int(input("Введіть число: "))

for num in range(1, x+1):
	k=0
	for num2 in range(1, num+1):
		if num % num2 ==0:
			k = k+1

	if k==2:
		print(f"{num} просте")
	else:
		print(f"{num}, не просте ")
