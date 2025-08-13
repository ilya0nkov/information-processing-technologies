def legendre_symbol(a, n):
    """
    Вычисляет символ Лежандра (a|n) с явным разложением на множители (свойство 2).
    """
    print(f"Вычисление символа Лежандра ({a}|{n}):")

    if n % 2 == 0 or n < 3:
        print(f"n = {n} не является нечетным простым числом ≥ 3")
        raise ValueError("n должно быть нечетным простым числом ≥ 3")

    a = a % n
    print(f"a после взятия по модулю n: {a}")

    if a == 0:
        print(f"a = {a}, возвращаем 0")
        return 0

    # Обработка отрицательных чисел (свойство 4)
    result = 1
    if a < 0:
        print("Применяем свойство 4 (обработка отрицательных чисел)")
        print(f"отрицательное a = {a}")
        a = -a
        result *= (-1) ** ((n - 1) // 2)  # (-1|n)
        print(f"Результат после применения свойства 4: {result}")

    # Разложение на множители 2^k * c (свойство 5)
    k = 0
    while a % 2 == 0:
        k += 1
        a //= 2
        print(f"Применяем свойство 5: a = {a}, k = {k}")

    if k > 0:
        print(f"Результат после применения свойства 5: {result}")
        result *= (-1) ** ((n ** 2 - 1) // 8) ** k  # (2|n)^k
        print(f"Результат после умножения на (2|n)^k: {result}")

    # Явное разложение на простые множители (свойство 2)
    factors = factorize(a)  # Функция разложения на простые множители
    print(f"Простые множители a: {factors}")

    for p in factors:
        print(f"Обработка простого множителя p = {p}")
        print("Применяем свойство 2")
        if p == 1:
            continue
        # Рекурсивный вызов для каждого простого множителя
        power = ((n % 4 - 1) * (p % 4 - 1)) // 4
        print(f"power = {power}")
        recursive_result = legendre_symbol(n % p, p)  # Исправлено: используем n % p
        print(f"Рекурсивный результат для (n|p): {recursive_result}")
        result *= (-1) ** power * recursive_result
        print(f"Текущий результат: {result}")

    print(f"Итоговый результат: {result}")
    return result

def factorize(x):
    factors = []
    if x < 0:
        factors.append(-1)
        x = -x
    # Обработка двойки
    while x % 2 == 0:
        factors.append(2)
        x //= 2
    # Обработка нечетных чисел
    i = 3
    while i * i <= x:
        while x % i == 0:
            factors.append(i)
            x //= i
        i += 2
    if x > 1:
        factors.append(x)
    return factors

# Примеры использования
print(legendre_symbol(4, 7))  # 1 (4 ≡ 2² mod 7)
print("------------")
print(legendre_symbol(15, 7))  # -1 (15 ≡ 1 mod 7 → (1|7) = 1, но 15 = 3*5 → (3|7)*(5|7) = (-1)*(-1) = 1)
print("------------")
print(legendre_symbol(3, 7))
print("-----------------")
print(legendre_symbol(24, 101*151))


print("-----------------")
print(legendre_symbol(6, 13))
