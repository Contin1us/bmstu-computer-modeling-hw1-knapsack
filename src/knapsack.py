from itertools import product


# Исходные данные задачи о рюкзаке

ITEMS = [
    {"name": "Навигационный модуль", "mass": 1.2, "value": 90},
    {"name": "Инерциальный датчик", "mass": 0.8, "value": 70},
    {"name": "Дополнительный датчик", "mass": 0.5, "value": 35},
    {"name": "Вычислительный модуль", "mass": 2.0, "value": 95},
    {"name": "Система связи", "mass": 1.5, "value": 80},
    {"name": "Дополнительный вычислитель", "mass": 1.0, "value": 55},
    {"name": "Модуль регистрации данных", "mass": 0.7, "value": 30},
    {"name": "Система мониторинга", "mass": 0.6, "value": 40},
]

# Максимально допустимая масса оборудования (кг)
MAX_MASS = 5.0

print("Список оборудования:")

for item in ITEMS:
    print(
        f"{item['name']}: "
        f"масса = {item['mass']} кг, "
        f"полезность = {item['value']}"
    )

print(f"\nОграничение по массе: {MAX_MASS} кг")


def brute_force(items, max_mass):
    # Количество элементов оборудования
    n = len(items)

    # Начальные значения лучшего решения
    best_value = 0
    best_mass = 0
    best_combination = []

    # Перебор всех возможных комбинаций
    for combination in product([0, 1], repeat=n):

        current_mass = 0
        current_value = 0
        selected_items = []

        # Подсчёт массы и полезности выбранного оборудования
        for i in range(n):
            if combination[i] == 1:
                current_mass += items[i]["mass"]
                current_value += items[i]["value"]
                selected_items.append(items[i]["name"])

        # Проверка ограничения по массе
        if current_mass <= max_mass:

            # Проверка, лучше ли текущее решение
            if current_value > best_value:
                best_value = current_value
                best_mass = current_mass
                best_combination = selected_items

    return best_combination, best_mass, best_value


if __name__ == "__main__":
    selected, total_mass, total_value = brute_force(ITEMS, MAX_MASS)

    print("\nРезультат полного перебора:")
    print("Выбранное оборудование:")

    for name in selected:
        print(f"- {name}")

    print(f"\nОбщая масса: {total_mass} кг")
    print(f"Суммарная полезность: {total_value}")