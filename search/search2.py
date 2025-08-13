class Record:
    def __init__(self, name, length, probability):
        self.name = name
        self.length = length
        self.probability = probability

    def __repr__(self):
        return f"{self.name} (L={self.length}, p={self.probability:.2f})"


def sort_records(records):
    """Сортировка записей по убыванию p_i / L_i."""
    decorated = []
    for idx, record in enumerate(records):
        ratio = record.probability / record.length
        decorated.append((-ratio, idx, record))  # Добавляем индекс для уникальности сравнений

    decorated.sort()  # Сортировка по возрастанию (-ratio), затем по индексу
    return [record for (_, _, record) in decorated]


def calculate_average_time(sorted_records):
    """Вычисление среднего времени доступа."""
    total_time = 0
    cumulative_length = 0
    for record in sorted_records:
        cumulative_length += record.length
        total_time += record.probability * cumulative_length
    return total_time


probabilities = [0.06, 0.125, 0.17, 0.025, 0.03, 0.20, 0.04, 0.05, 0.20, 0.10]

records0 = [
    Record("A", 4, 2/3),
    Record("B", 1, 1/3),
]
records = [
    Record("A", length=5, probability=probabilities[0]),
    Record("B", length=2, probability=probabilities[1]),
    Record("C", length=8, probability=probabilities[2]),
    Record("D", length=3, probability=probabilities[3]),
    Record("E", length=1, probability=probabilities[4]),
    Record("F", length=4, probability=probabilities[5]),
    Record("G", length=6, probability=probabilities[6]),
    Record("H", length=7, probability=probabilities[7]),
    Record("I", length=9, probability=probabilities[8]),
    Record("J", length=2, probability=probabilities[9]),
]

# Проверка суммы вероятностей
print(f"Сумма вероятностей: {sum(record.probability for record in records):.2f}")  # Должно быть 1.00

# Оптимальная сортировка
sorted_records = sort_records(records)
print("\nОптимальный порядок записей:")
for idx, record in enumerate(sorted_records, 1):
    ratio = record.probability / record.length
    print(f"{idx}. {record} | p/L = {ratio:.3f}")

# Среднее время доступа
average_time = calculate_average_time(sorted_records)
print(f"\nСреднее время доступа: {average_time:.2f}")

average_time_before = calculate_average_time(records)
print(f"\nСреднее время доступа до сортировки: {average_time_before:.2f}")


