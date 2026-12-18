import random

def get_students():
    return ["Студент1", "Студент2", "Студент3", "Студент4", "Студент5"]

def get_labs():
    return (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

def get_scores():
    scores = []
    for student in get_students():
        marks = []
        for lab in get_labs():
            marks.append(random.randint(50, 100))
        scores.append(marks)
    return scores

def get_details(scores, name=None):
    result = []
    for i in range(len(get_students())):
        row = [get_students()[i]]
        for j in range(len(get_labs())):
            row.append([get_labs()[j], scores[i][j]])
        if row[0] == name:
            return row
        result.append(row)
    return result

def get_summary(scores):
    result = []
    for i in range(len(get_students())):
        marks = scores[i]
        average = round(sum(marks) / len(marks), 1)
        result.append((get_students()[i], max(marks), min(marks), average))
    return result

def sort_summary(summary, column):
    # column: 0 - прізвище, 1 - максимум, 2 - мінімум, 3 - середній бал
    if column == 0:
        return sorted(summary, key=lambda row: row[0])
    return sorted(summary, key=lambda row: row[column], reverse=True)

scores = get_scores()
summary = get_summary(scores)

print("Студенти:", get_students())
print("Номери робіт:", get_labs())
print("\nДетальні результати всіх студентів:")
print(get_details(scores))
print("\nДетальні результати Студент1:")
print(get_details(scores, "Студент1"))
print("\nЗведена статистика (прізвище, макс., мін., середній):")
print(summary)
print("\nЗа прізвищем:", sort_summary(summary, 0))
print("\nЗа максимальним балом:", sort_summary(summary, 1))
print("\nЗа мінімальним балом:", sort_summary(summary, 2))
print("\nЗа середнім балом:", sort_summary(summary, 3))
