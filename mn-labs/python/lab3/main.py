import math

def liniya(a1,a2,b1,b2):
	if a1 == a2:
		print("прямі паралельні")
	else:
		x=(b2-b1)/(a1-a2)
		y=a1*x+b1
		print(f"X = {x}; Y = {y}")

def parabola(a1,a2,b1,b2,c1):
	D = (b2-b1)**2-4*a1*(c1-b2)
	if D > 0:
		x1 = (a2 - b1 + math.sqrt(D)) / (2 * a1)
		x2 = (a2 - b1 - math.sqrt(D)) / (2 * a1)
		print(f"X1 = {x1}; Y1 = {a2 * x1 + b2}")
		print(f"X2 = {x2}; Y2 = {a2 * x2 + b2}")
	elif D == 0:
		x=(a1-b1)/(2*a1)
		print(f"x1={x1}; y1={a2*x1+b2}")
	else:
		print("Парабола не перетинається")

print("Доброго дня")
print("Програма визначає точку перетину двох кривих.")
print("Можливі два варіанти: 1 пошук перетину двох прямих. 2 пошук перетину параболи та прямої")

while True:
	choise = int(input("1 чи 2: "))
	if choise == 1 or choise == 2:
		break
	else:
		print("Повторіть операцію")
if choise == 1:
	print("Коефіцієнти першої прямої: ")
	a1 = float(input("a1: "))
	b1 = float(input("b1: "))
	print("Коефіцієнти другої прямої: ")
	a2 = float(input("a2: "))
	b2 = float(input("b2: "))
	liniya(a1, a2, b1, b2)
elif choise == 2:
	print("Коефіцієнти параболи: ")
	a1 = float(input("a1: "))
	b1 = float(input("b1: "))
	c1 = float(input("c1: "))
	print("Коефіцієнти прямої: ")
	a2 = float(input("a2: "))
	b2 = float(input("b2: "))
	parabola(a1, a2, b1, b2, c1)

