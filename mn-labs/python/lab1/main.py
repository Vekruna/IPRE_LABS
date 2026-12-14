print("Доброго дня. Програма допоможе порахувати розмір отвору, який необхідний для вільного проходження в ньому прямокутної деталі \n")
w = float(input("Введіть ширину: "))
h = float(input("Введіть висоту: "))
p = float(input("Введіть запас діаметру у відсотках: "))

PI = 3.14
d_min = (w**2+h**2)**0.5
d_zapas = d_min * (1+p/100)

excess_percent = ((d_zapas / d_min)**2-1)*100

print(f"Дані: {w} x {h}")
print(f"Запас діаметру {p}%")
print(f"Результати: ")
print(f"Діаметр: {round(d_min,2)}")
print(f"Діаметр з запасом: {round(d_zapas,2)}")
print(f"Надлишкова площа: {round(excess_percent, 2)}%")

