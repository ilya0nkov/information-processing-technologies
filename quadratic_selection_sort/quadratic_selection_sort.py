import math


def quadratic_selection_sort(arr, verbose=False):
    n = len(arr)
    if n == 0:
        return []

    sqrt_n = int(math.isqrt(n))
    if sqrt_n * sqrt_n < n:
        sqrt_n += 1

    groups = []
    for i in range(sqrt_n):
        start = i * sqrt_n
        end = start + sqrt_n
        group = arr[start:end]
        if group:
            groups.append(group)

    # Вывод начального разбиения
    if verbose:
        print("=" * 50)
        print(f"Исходный массив ({n} элементов):\n{arr}")
        print("\nШаг 1: Разбиение на группы")
        for i, group in enumerate(groups):
            print(f"Группа {i + 1}: {group}")

    leaders = []
    for group_idx, group in enumerate(groups):
        if not group:
            continue
        max_val = max(group)
        max_pos = group.index(max_val)
        leaders.append((max_val, group_idx, max_pos))

    if verbose:
        print("\nШаг 2: Начальные лидеры групп")
        for ld in leaders:
            print(f"Группа {ld[1] + 1}: лидер = {ld[0]}")

    sorted_result = []
    step = 3
    prev_group_sizes = [len(g) for g in groups]

    while leaders:
        if verbose:
            print("\n" + "=" * 50)
            print(f"Шаг {step}: Выбор максимального элемента")

        current_max = max(leaders, key=lambda x: x[0])
        max_val, group_idx, elem_idx = current_max
        sorted_result.append(max_val)

        if verbose:
            print(f"Выбран элемент {max_val} из группы {group_idx + 1}")
            print(f"Текущий результат: {sorted_result}")

        groups[group_idx].pop(elem_idx)

        if verbose:
            print(f"\nСостояние групп после удаления:")
            for i, g in enumerate(groups):
                print(f"Группа {i + 1}: {g} (было {prev_group_sizes[i]} элементов)")

        if groups[group_idx]:
            new_max_val = max(groups[group_idx])
            new_max_pos = groups[group_idx].index(new_max_val)
            for i in range(len(leaders)):
                if leaders[i][1] == group_idx:
                    leaders[i] = (new_max_val, group_idx, new_max_pos)

            if verbose:
                print(f"\nОбновление лидера группы {group_idx + 1}:")
                print(f"Новый лидер: {new_max_val}")
        else:
            leaders = [ld for ld in leaders if ld[1] != group_idx]
            if verbose:
                print(f"\nГруппа {group_idx + 1} опустела и удалена из лидеров")

        prev_group_sizes = [len(g) for g in groups]
        step += 1

    if verbose:
        print("\n" + "=" * 50)
        print("Финальный результат:")

    return sorted_result


# Пример использования с выводом
arr3 = [
    512, 170, 153, 200, 908, 897, 275, 653, 653, 426, 704, 562, 765, 803, 677, 423,
    100, 999, 321, 555, 888, 111, 222, 333, 444, 666, 777, 101, 202, 303, 404, 505, 1, 1000, 10, 600
]

print("Запуск с подробным выводом:")
sorted_arr = quadratic_selection_sort(arr3, verbose=True)
print("\nИтоговый отсортированный массив:")
print(sorted_arr)
print(f"Длина: {len(sorted_arr)}")