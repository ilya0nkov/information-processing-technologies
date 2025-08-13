import random


def tonelli_shanks(a, p):
    # Проверка, что a квадратичный вычет (по условию)
    if pow(a, (p - 1) // 2, p) != 1:
        raise ValueError(f"{a} не квадратичный вычет по модулю {p}")

    # Случай 1: p ≡ 3 mod 4
    if p % 4 == 3:
        x = pow(a, (p + 1) // 4, p)
        return x

    # Случай 2: p ≡ 5 mod 8
    if p % 8 == 5:
        power = (p - 1) // 4
        if pow(a, power, p) == 1:
            return pow(a, (p + 3) // 8, p)
        else:
            return (2 * a * pow(4 * a, (p - 5) // 8, p)) % p

    # Общий случай: поиск квадратичного невычета
    # Разложение p-1 = q * 2^n
    q = p - 1
    n = 0
    while q % 2 == 0:
        q //= 2
        n += 1

    # Поиск квадратичного невычета c
    c = 2
    while pow(c, (p - 1) // 2, p) == 1:
        c = random.randint(2, p - 1)

    # Инициализация переменных
    z = pow(c, q, p)
    r = n
    t = pow(a, (q - 1) // 2, p)
    x = (a * t) % p
    b = (x * t) % p

    while True:
        if b % p == 1:
            return x
        # Находим наименьшее m
        m = 1
        while m < r:
            if pow(b, 1 << m, p) == 1:
                break
            m += 1

        if m == r:
            raise ValueError("Решение не найдено")

        # Обновление переменных
        t = pow(z, 1 << (r - m - 1), p)
        z = pow(t, 2, p)
        x = (x * t) % p
        b = (b * z) % p
        r = m


# Пример использования
if __name__ == "__main__":
    a = 62
    p = 13
    x = tonelli_shanks(a, p)
    print(f"Корни: {x} и {p - x}")  # Вывод: 6 и 7 (6² ≡ 10 mod 13)


    #  O(logp)