from src.knapsack import ITEMS, MAX_MASS, brute_force
from src.greedy import greedy_by_ratio


print("\nСРАВНЕНИЕ АЛГОРИТМОВ ОПТИМИЗАЦИИ")
print(f"Ограничение по массе: {MAX_MASS} кг")

# Полный перебор
brute_items, brute_mass, brute_value = brute_force(ITEMS, MAX_MASS)

# Жадный алгоритм
greedy_items, greedy_mass, greedy_value = greedy_by_ratio(ITEMS, MAX_MASS)

# Вывод результатов полного перебора
print("\n--- ПОЛНЫЙ ПЕРЕБОР ---")
print("Выбранное оборудование:")

for name in brute_items:
    print(f"- {name}")

print(f"Общая масса: {brute_mass} кг")
print(f"Суммарная полезность: {brute_value}")


# Вывод результатов жадного алгоритма
print("\n--- ЖАДНЫЙ АЛГОРИТМ ---")
print("Выбранное оборудование:")

for name in greedy_items:
    print(f"- {name}")

print(f"Общая масса: {greedy_mass} кг")
print(f"Суммарная полезность: {greedy_value}")

# Расчёт отклонения жадного алгоритма от точного решения
deviation = (
    (brute_value - greedy_value) / brute_value
) * 100

print("\n--- СРАВНЕНИЕ РЕЗУЛЬТАТОВ ---")
print(f"Разница в полезности: {brute_value - greedy_value}")
print(f"Отклонение жадного алгоритма: {deviation:.2f}%")