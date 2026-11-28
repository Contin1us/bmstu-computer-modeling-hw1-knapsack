def greedy_by_ratio(items, max_mass):
    # Сортируем оборудование по полезности на единицу массы
    sorted_items = sorted(
        items,
        key=lambda item: item["value"] / item["mass"],
        reverse=True
    )

    # Начальные значения результата
    total_mass = 0
    total_value = 0
    selected_items = []

    # Последовательно рассматриваем отсортированное оборудование
    for item in sorted_items:

        # Проверяем, поместится ли оборудование в оставшуюся массу
        if total_mass + item["mass"] <= max_mass:

            # Если помещается, добавляем его
            selected_items.append(item["name"])
            total_mass += item["mass"]
            total_value += item["value"]

    return selected_items, total_mass, total_value