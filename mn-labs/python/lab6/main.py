import random

name = ("Vadym", "Dmytro", "Mykola", "Bohdan", "Oleg", "Josh")
age = (18, 18, 17, 20, 19, 16)
lang = ("C++","C","Python","Assembly","Java", )

def candidat():
	candidates={}
	for i in range(len(name)):
		count = random.randint(1, len(lang))
		know = random.sample(lang, count)

		skils = {}
		for langs in know:
			skils[langs]=random.randint(50,100)
		
		candidates[i + 1] = {"name": name[i], "age":age, "skils": skils}
	return candidates

result = candidat()

def sort(candidats, priority):
	def rating(item):
		total=0
		for langs in priority:
			total += item[1]["skils"].get(langs, 0)
		return total

	return dict(sorted(candidates.item(), key=rating, reverse=True))


print("Програма виводить рейтинг найкращих кандидатів на посаду програміста")

result=candidat()
print(result)
priority = input("Введіть мови через пробіл: ").split()
print("Вибрані мови:", priority)
