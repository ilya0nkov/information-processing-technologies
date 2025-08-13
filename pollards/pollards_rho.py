import math
import random
from math import gcd


def pollards_rho_algorithm(N, epsilon=0.1, max_attempts=10):
    for d in [2, 3, 5]:
        if N % d == 0:
            return d

    # Вычисление T_i
    def compute_Ti(N, epsilon):
        inner_sqrt = math.sqrt(2 * math.sqrt(N) * math.log(1 / epsilon) + 1)
        return 4 * math.ceil(inner_sqrt)

    Ti = compute_Ti(N, epsilon)

    # многочлен f(x) = x² + 1
    def f(x):
        return (x * x + 1) % N

    # Основной цикл алгоритма
    for _ in range(max_attempts):
        # начальное значение x0
        x0 = random.randint(1, N - 1)
        sequence = [x0]

        for i in range(1, Ti + 1):
            next_x = f(sequence[-1])
            sequence.append(next_x)

            # определение m и k
            m = (i).bit_length() - 1  # m: 2^m ≤ i < 2^(m+1)
            k = (1 << m) - 1          # k = 2^m - 1

            # Проверка условия k < i (т.к. последовательность начинается с x0)
            if k < len(sequence) - 1:
                d = gcd(abs(sequence[i] - sequence[k]), N)
                if 1 < d < N:
                    return d
                elif d == N:
                    # Перезапуск с новым x0
                    break

    return None  # Делитель не найден


# Пример использования
if __name__ == "__main__":
    test_numbers = [49, 5764801, 1045634549, 7, 1045634551, 101*131*151]
    for num in test_numbers:
        factor = pollards_rho_algorithm(num)
        print(f"Делитель числа {num}: {factor}")
