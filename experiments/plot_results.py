import csv
import matplotlib.pyplot as plt

# Списки для хранения результатов
mass_limits = []
brute_values = []
greedy_values = []
deviations = []


# Читаем результаты эксперимента из CSV
with open("results/mass_results.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        mass_limits.append(float(row["max_mass"]))
        brute_values.append(float(row["brute_value"]))
        greedy_values.append(float(row["greedy_value"]))
        deviations.append(round(float(row["deviation"]), 2))

print("Данные из CSV успешно загружены:")
print("Ограничения массы:", mass_limits)
print("Полный перебор:", brute_values)
print("Жадный алгоритм:", greedy_values)
print("Отклонения:", deviations)


# Построение графика полезности
plt.figure(figsize=(10, 6))

plt.plot(mass_limits, brute_values, marker="o", label="Полный перебор")
plt.plot(mass_limits, greedy_values, marker="s", label="Жадный алгоритм")

plt.xlabel("Максимально допустимая масса, кг")
plt.ylabel("Суммарная полезность")
plt.title("Зависимость полезности от допустимой массы")

plt.grid(True)
plt.legend()

plt.savefig("results/mass_comparison.png", dpi=300)
plt.show()


# Построение графика отклонения
plt.figure(figsize=(10, 6))

plt.plot(
    mass_limits,
    deviations,
    marker="o",
    color="red",
    label="Отклонение жадного алгоритма"
)

plt.xlabel("Максимально допустимая масса, кг")
plt.ylabel("Отклонение, %")
plt.title("Зависимость отклонения от допустимой массы")

plt.grid(True)
plt.legend()

plt.savefig("results/deviation_comparison.png", dpi=300)
plt.show()