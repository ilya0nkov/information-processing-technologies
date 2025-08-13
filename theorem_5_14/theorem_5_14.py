import math
from math import gcd


def is_prime(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    for i in range(5, int(math.sqrt(n)+2)):
        if n % i == 0:
            return False
    return True


def prime_factors(n):
    factors = set()
    while n % 2 == 0:
        factors.add(2)
        n = n // 2
    i = 3
    while i * i <= n:
        while n % i == 0:
            factors.add(i)
            n = n // i
        i += 2
    if n > 2:
        factors.add(n)
    return factors


def check_theorem_5_14(F, R):
    if R <= 0 or R >= F:
        return False  # Условие 0 < R < F не выполнено

    N = F * R + 1
    primes_q = prime_factors(F)

    if not primes_q:
        return False  # F должен иметь хотя бы один простой делитель

    for q in primes_q:
        found = False
        # Перебор a ∈ Z_N^* (от 2 до N-1)
        for a in range(2, N):
            if gcd(a, N) != 1:
                continue  # Пропускаем a

            # Проверка первого условия: a^(N-1) ≡ 1 mod N
            if pow(a, N - 1, N) != 1:
                continue

            # Проверка второго условия: gcd(a^((N-1)/q) - 1, N) = 1
            power = (N - 1) // q
            a_exp = pow(a, power, N)
            if gcd(a_exp - 1, N) == 1:
                found = True
                break  # Подходящее a найдено для текущего q

        if not found:
            return False   # Нет подходящего a для q

    return True  # Все условия теоремы выполнены, N простое


# Примеры использования
if __name__ == "__main__":
    F, R = 4, 1
    print(f"N = {F * R + 1}, Теорема выполняется: {check_theorem_5_14(F, R)}")  # True
    print(f"проверка : {is_prime(int(F*R+1))}")

    F, R = 5, 2
    print(f"N = {F * R + 1}, Теорема выполняется: {check_theorem_5_14(F, R)}")  # True
    print(f"проверка : {is_prime(int(F*R+1))}")

    F, R = 3, 1
    print(f"N = {F * R + 1}, Теорема выполняется: {check_theorem_5_14(F, R)}")  # False
    print(f"проверка : {is_prime(int(F*R+1))}")

    F, R = 8, 6
    print(f"N = {F * R + 1}, Теорема выполняется: {check_theorem_5_14(F, R)}")  # False
    print(f"проверка : {is_prime(int(F*R+1))}")