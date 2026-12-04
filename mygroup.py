groupmates = [
    {
        "name": "Александр",
        "surname": "Иванов",
        "exams": ["Информатика", "ЭЭиС", "Web"],
        "marks": [4, 3, 5]
    },
    {
        "name": "Иван",
        "surname": "Петров",
        "exams": ["История", "АиГ", "КТП"],
        "marks": [4, 4, 4]
    },
    {
        "name": "Кирилл",
        "surname": "Смирнов",
        "exams": ["Философия", "ИС", "КТП"],
        "marks": [5, 5, 5]
    },
    {
        "name": "Дмитрий",
        "surname": "Кузнецов",
        "exams": ["Информатика", "Web"],
        "marks": [3, 4]
    },
    {
        "name": "Анна",
        "surname": "Сидорова",
        "exams": ["История", "ИС"],
        "marks": [5, 5]
    }
]

def print_students(students):
    print(u"Имя".ljust(15), u"Фамилия".ljust(10), u"Экзамены".ljust(30), u"Оценки".ljust(20))
    for student in students:
        print(student["name"].ljust(15), 
              student["surname"].ljust(10), 
              str(student["exams"]).ljust(30), 
              str(student["marks"]).ljust(20))

def filter_students_by_average(students, threshold):
    filtered_list = []
    for student in students:
        marks = student["marks"]
        if len(marks) > 0:
            average = sum(marks) / len(marks)
            if average > threshold:
                filtered_list.append(student)
    return filtered_list

try:
    user_input = input("Введите минимальный средний балл для фильтрации: ")
    threshold = float(user_input)

    print(f"\nСтуденты со средним баллом выше {threshold}:")
    filtered_group = filter_students_by_average(groupmates, threshold)
    
    if filtered_group:
        print_students(filtered_group)
    else:
        print("Студентов с таким средним баллом не найдено.")

except ValueError:
    print("Ошибка: Пожалуйста, введите числовое значение для среднего балла.")