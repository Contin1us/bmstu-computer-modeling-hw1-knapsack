import time
import csv
import matplotlib.pyplot as plt

from src.knapsack import ITEMS, brute_force
from src.greedy import greedy_by_ratio


# Количество элементов для исследования
item_counts = [8, 10, 12, 14, 16, 18, 20]

# Ограничение по массе
MAX_MASS = 5.0
# Количество повторных измерений
REPEATS = 10

# Списки для хранения результатов
brute_times = []
greedy_times = []

# Формируем наборы оборудования разного размера
for n in item_counts:

    # Создаём набор нужного размера
    test_items = []

    for i in range(n):
        item = ITEMS[i % len(ITEMS)].copy()
        item["name"] = f"Элемент {i + 1}"
        test_items.append(item)

    # Измеряем время полного перебора
    brute_total_time = 0

    for _ in range(REPEATS):
        start = time.perf_counter()
        brute_force(test_items, MAX_MASS)
        end = time.perf_counter()

        brute_total_time += end - start

    # Вычисляем среднее время полного перебора
    average_brute_time = brute_total_time / REPEATS
    brute_times.append(average_brute_time)

    # Измеряем время жадного алгоритма
    greedy_total_time = 0

    for _ in range(REPEATS):
        start = time.perf_counter()
        greedy_by_ratio(test_items, MAX_MASS)
        end = time.perf_counter()

        greedy_total_time += end - start

    # Вычисляем среднее время жадного алгоритма
    average_greedy_time = greedy_total_time / REPEATS
    greedy_times.append(average_greedy_time)

    print(
        f"Количество элементов: {n}, "
        f"полный перебор: {average_brute_time:.6f} сек, "
        f"жадный алгоритм: {average_greedy_time:.6f} сек"
    )

# Сохраняем результаты измерения времени
with open("results/time_results.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow(["Количество элементов", "Полный перебор, сек", "Жадный алгоритм, сек"])

    for i in range(len(item_counts)):
        writer.writerow([
            item_counts[i],
            brute_times[i],
            greedy_times[i]
        ])

print("\nРезультаты измерения времени сохранены.")

# Построение графика времени выполнения
plt.figure(figsize=(10, 6))

plt.plot(
    item_counts,
    brute_times,
    marker="o",
    label="Полный перебор"
)

plt.plot(
    item_counts,
    greedy_times,
    marker="s",
    label="Жадный алгоритм"
)

plt.xlabel("Количество элементов оборудования")
plt.ylabel("Время выполнения, сек")
plt.title("Зависимость времени выполнения от количества элементов")

# Логарифмическая шкала для наглядного сравнения
plt.yscale("log")

# Настраиваем сетку графика
plt.grid(True, which="major", linestyle="-", linewidth=0.7, alpha=0.6)
plt.grid(True, which="minor", linestyle=":", linewidth=0.4, alpha=0.25)
plt.legend()

plt.savefig("results/time_comparison.png", dpi=300)
plt.show()