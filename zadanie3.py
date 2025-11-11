print("Введите данные студента в формате: имя возраст группа оценка")
print("Пример: Дмитрий 19 ИС-4 4.5")

user_input = input("Введите данные: ")

data_parts = user_input.split()

if len(data_parts) < 4:
    print("Ошибка! Введите все данные в правильном формате")
else:
    student_data = {
        "имя": data_parts[0],
        "возраст": data_parts[1],
        "группа": data_parts[2],
        "оценка": data_parts[3]
    }

    status_input = input("Студент учится? (да/нет): ")
    if status_input.lower() == "да":
        student_data["статус"] = "учится"
    else:
        student_data["статус"] = "отчислен"

    print("\nИтоговая структура данных:")
    for key, value in student_data.items():
        print(f"{key}: {value}")

    print()

    print(
        f"Студент группы {student_data['группа']}, его имя – {student_data['имя']}. Статус – {student_data['статус']}")

