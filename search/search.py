class Record:
    def __init__(self, name, length, probability):
        self.name = name
        self.length = length
        self.probability = probability

    def __repr__(self):
        return f"{self.name} (L={self.length}, p={self.probability})"


def sort_records(records):
    # список кортежей (отношение, запись)
    decorated = []
    for record in records:
        ratio = record.probability / record.length
        decorated.append((ratio, record))

    # Сортируем по убыванию отношения
    decorated.sort(reverse=True)

    # Возвращаем только записи
    return [record for (ratio, record) in decorated]


def tape_search(sorted_records, target_name):
    """Поиск записи на отсортированной ленте."""
    total_length = 0
    for record in sorted_records:
        if record.name == target_name:
            return total_length + record.length  # Время доступа = сумма длин до записи + её длина
        total_length += record.length
    return -1  # Запись не найдена


# Пример из текста
records = [
    Record("A", 4, 2/3),
    Record("B", 1, 1/3),
]



# Оптимальная сортировка
sorted_records = sort_records(records)
print("Отсортированные записи:", sorted_records)

# Поиск записи "A"
search_time = tape_search(sorted_records, "A")
print(f"Время доступа к записи 'A': {search_time}")

# Расчет среднего времени доступа (для проверки)
average_time = sum(
    record.probability * (sum(r.length for r in sorted_records[:i]) + record.length)
    for i, record in enumerate(sorted_records, start=1)
)
print(f"Среднее время доступа: {average_time:.2f}")