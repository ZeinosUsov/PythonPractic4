products = []

print("Добавление товаров в магазин")

while True:
    print("\nВведите данные товара:")
    name = input("Название товара: ")
    price = int(input("Цена товара: "))
    quantity = int(input("Количество товара: "))
    category = input("Категория товара: ")

    product = {
        "название": name,
        "цена": price,
        "количество": quantity,
        "категория": category
    }
    products.append(product)

    print(f"Добавлен товар: {name}")

    more = input("\nДобавить еще товар? (да/нет): ")
    if more.lower() != 'да':
        break

print("\n" + "=" * 50)
print("Товары по возрастанию цены:")
products_asc = sorted(products, key=lambda x: x["цена"])
for product in products_asc:
    print(f"Товар: {product['название']} | Цена: {product['цена']} | Категория: {product['категория']}")

print("\n" + "=" * 50)

print("Товары по убыванию цены:")
products_desc = sorted(products, key=lambda x: x["цена"], reverse=True)
for product in products_desc:
    print(f"Товар: {product['название']} | Цена: {product['цена']} | Категория: {product['категория']}")

print("\n" + "=" * 50)

print("Товары в наличии (количество > 0):")
available_products = list(filter(lambda x: x["количество"] > 0, products))
for product in available_products:
    print(
        f"Товар: {product['название']} | Цена: {product['цена']} | Количество: {product['количество']} | Категория: {product['категория']}")

print("\n" + "=" * 50)

total_value = 0
print("Расчет стоимости товаров:")
for product in products:
    product_total = product["цена"] * product["количество"]
    total_value += product_total
    print(f"Товар: {product['название']}")
    print(f"Цена за штуку: {product['цена']:.2f} руб.")
    print(f"Количество: {product['количество']}")
    print(f"Итоговая стоимость: {product_total:.2f} руб.")
    print()

print(f"Общая стоимость всех товаров на складе: {total_value} руб.")

print("\n" + "=" * 50)

most_expensive = max(products, key=lambda x: x["цена"])
cheapest = min(products, key=lambda x: x["цена"])

print(f"Самая дорогая позиция: {most_expensive['название']} - {most_expensive['цена']:.2f} руб.")
print(f"Самая дешёвая позиция: {cheapest['название']} - {cheapest['цена']:.2f} руб.")



