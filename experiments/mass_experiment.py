import csv

from src.knapsack import ITEMS
from src.knapsack import brute_force
from src.greedy import greedy_by_ratio

# Значения допустимой массы для эксперимента
mass_limits = [2, 3, 4, 5, 6, 7]
# Список для хранения результатов эксперимента
results = []

# Проводим эксперимент для каждого ограничения массы
for max_mass in mass_limits:

    # Запускаем полный перебор
    _, brute_mass, brute_value = brute_force(ITEMS, max_mass)

    # Запускаем жадный алгоритм
    _, greedy_mass, greedy_value = greedy_by_ratio(ITEMS, max_mass)

    if brute_value > 0:
        deviation = (brute_value - greedy_value) / brute_value * 100
    else:
        deviation = 0

    results.append({
        "max_mass": max_mass,
        "brute_mass": brute_mass,
        "brute_value": brute_value,
        "greedy_mass": greedy_mass,
        "greedy_value": greedy_value,
        "deviation": deviation
    })
    print(f"\nОграничение массы: {max_mass} кг")
    print(f"Полный перебор: масса = {brute_mass} кг, полезность = {brute_value}")
    print(f"Жадный алгоритм: масса = {greedy_mass} кг, полезность = {greedy_value}")
    print(f"Отклонение: {deviation:.2f}%")

# Сохраняем результаты в CSV-файл
with open("results/mass_results.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=results[0].keys())

    writer.writeheader()
    writer.writerows(results)

print("\nРезультаты сохранены в results/mass_results.csv")