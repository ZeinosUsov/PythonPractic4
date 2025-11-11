students = []

while True:
    name = input("Имя студента: ")
    age = input("Возраст: ")

    print("Введите оценки через пробел (например: 4 5 3 4):")
    grades_input = input()
    grades = list(map(int, grades_input.split()))

    while True:
        status_input = input("Статус (активен/1 или отчислен/2): ").lower()
        if status_input in ["активен", "1"]:
            status = "активен"
            break
        elif status_input in ["отчислен", "2"]:
            status = "отчислен"
            break
        else:
            print("Ошибка! Введите 'активен', '1', 'отчислен' или '2'")

    student = {
        "имя": name,
        "возраст": age,
        "оценки": grades,
        "статус": status
    }
    students.append(student)

    print(f"Добавлен студент: {name}, возраст {age}, статус: {status}")

    more = input("\nДобавить еще студента? (да/нет): ")
    if more.lower() != 'да':
        break

print("\n" + "=" * 50)
print("**Список всех студентов:**")
for student in students:
    total = sum(student["оценки"])
    avg = total / len(student["оценки"])
    grades_str = " | ".join(str(g) for g in student["оценки"])

    status_text = "учится" if student["статус"] == "активен" else "отчислен"

    print(
        f"{student['имя']}, возраст - {student['возраст']}, оценки - {grades_str}, статус - {status_text}, средний балл = {avg:.2f}")

print("\n" + "=" * 50)
best_student = None
best_avg = 0

for student in students:
    total = sum(student["оценки"])
    avg = total / len(student["оценки"])

    if avg > best_avg:
        best_avg = avg
        best_student = student

if best_student:
    print(f"Самый высокий балл у студента {best_student['имя']}, его средний балл = {best_avg:.2f}")

print("\n" + "=" * 50)
print("**Студенты со средним баллом ≥ 4.0:**")
found = False
for student in students:
    total = sum(student["оценки"])
    avg = total / len(student["оценки"])

    if avg >= 4.0:
        print(f"{student['имя']}, средний балл = {avg:.2f}")
        found = True

if not found:
    print("Студентов с баллом ≥ 4.0 не найдено")

print("\n" + "=" * 50)
print("**Отчисленные студенты:**")
expelled_count = 0
for student in students:
    if student["статус"] == "отчислен":
        expelled_count += 1
        grades_str = " | ".join(str(g) for g in student["оценки"])
        print(f"Имя: {student['имя']}, оценки: {grades_str}")

print(f"\nВсего отчисленных студентов: {expelled_count}")


