import requests
import json


def get_users_from_api():
    url = "https://jsonplaceholder.typicode.com/users"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            users_data = response.json()
            return users_data
        else:
            print(f"Ошибка: статус-код {response.status_code}")
            return None

    except requests.exceptions.RequestException as e:
        print(f"Ошибка при запросе: {e}")
        return None


def save_users_to_file(users_data):
    try:
        with open('users.json', 'w', encoding='utf-8') as file:
            json.dump(users_data, file, ensure_ascii=False, indent=4)
    except Exception as e:
        print(f"Ошибка при сохранении файла: {e}")


def load_users_from_file():
    try:
        with open('users.json', 'r', encoding='utf-8') as file:
            users_data = json.load(file)
        return users_data
    except FileNotFoundError:
        print("Файл users.json не найден")
        return None


def search_users_by_name(users_data, query):
    results = []
    query_lower = query.lower()

    for user in users_data:
        if query_lower in user['name'].lower():
            results.append(user)

    return results


def print_user_search(user):
    print(
        f"Имя: {user['name']} | Username: {user['username']} | Email: {user['email']} | Phone: {user['phone']} | Website: {user['website']}")


def print_user_with_id(user):
    print(
        f"ID - {user['id']} | Имя: {user['name']} | Username: {user['username']} | Email: {user['email']} | Phone: {user['phone']} | Website: {user['website']}")


def delete_user_by_id(users_data, user_id):
    for i, user in enumerate(users_data):
        if user['id'] == user_id:
            deleted_user = users_data.pop(i)
            print(f"Пользователь {deleted_user['name']} удалён!")
            return True
    return False


def main():
    users_data = get_users_from_api()
    if users_data:
        save_users_to_file(users_data)
    else:
        users_data = load_users_from_file()
        if not users_data:
            print("Не удалось получить данные")
            return

    print("\n" + "=" * 60)
    print("ПОИСК ПО ИМЕНИ")
    print("=" * 60)

    while True:
        query = input("\nВведите желаемый запрос (или 0, если хотите выйти): ").strip()

        if query == '0':
            break

        if query:
            results = search_users_by_name(users_data, query)
            if results:
                print("\n" + "=" * 60)
                print("НАЙДЕНЫ СОВПАДЕНИЯ")
                print("=" * 60)
                for user in results:
                    print_user_search(user)
                print("=" * 60)
            else:
                print("\n" + "=" * 60)
                print("СОВПАДЕНИЙ НЕ НАЙДЕНО")
                print("=" * 60)

    print("\n" + "=" * 60)
    print("УДАЛЕНИЕ ПОЛЬЗОВАТЕЛЕЙ ПО ID")
    print("=" * 60)

    while True:
        print("\nТЕКУЩИЙ СПИСОК ПОЛЬЗОВАТЕЛЕЙ:")
        print("=" * 60)
        for user in users_data:
            print_user_with_id(user)
        print("=" * 60)

        try:
            user_id = int(input("\nВведите ID, который вы хотите удалить (или 0 для выхода): "))

            if user_id == 0:
                break

            if delete_user_by_id(users_data, user_id):
                save_users_to_file(users_data)
                print("\n" + "=" * 60)
                print("ФАЙЛ ОБНОВЛЕН")
                print("=" * 60)
            else:
                print("\n" + "=" * 60)
                print("ТАКОГО ID НЕТ, ПОПРОБУЙТЕ СНОВА")
                print("=" * 60)

        except ValueError:
            print("\n" + "=" * 60)
            print("ПОЖАЛУЙСТА, ВВЕДИТЕ ЧИСЛОВОЙ ID")
            print("=" * 60)


if __name__ == "__main__":
    main()