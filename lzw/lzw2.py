from math import log2, ceil


def get_binary_representation(character):
    """Возвращает бинарное представление символа в UTF-8 без пробелов"""
    return ''.join(f"{byte:08b}" for byte in character.encode('utf-8'))


def lzw_compress(input_str):
    print("Шаг\tСловарь\t\tНомер слова\tКодовые слова\tЗатраты(бит)")

    # Инициализация словаря с сохранением порядка и уникальности
    dictionary = []
    for char in input_str:
        if char not in dictionary:
            dictionary.append(char)

    total_bits = 0
    pos = 0
    step = 1

    while pos < len(input_str):
        current_char = input_str[pos]
        longest_match = current_char
        remaining_chars = len(input_str) - pos

        # Поиск максимального совпадения в словаре
        for possible_length in range(1, remaining_chars + 1):
            test_sequence = input_str[pos:pos + possible_length]
            if test_sequence in dictionary:
                longest_match = test_sequence
            else:
                break

        # Определение кода для кодирования
        if len(longest_match) == 1:
            code = 0
            encoded = get_binary_representation(longest_match)
        else:
            prefix = longest_match[:-1]
            code = dictionary.index(prefix) + 1
            bits_needed = ceil(log2(len(dictionary) + 1))
            encoded = format(code, f'0{bits_needed}b')

        # Добавление новой последовательности в словарь
        new_entry = input_str[pos:pos + len(longest_match) + 1]
        if len(new_entry) > len(longest_match) and new_entry not in dictionary:
            dictionary.append(new_entry)

        # Вывод результатов
        bits = len(encoded)
        print(f"{step:<5} {longest_match:<12} {code:>8} {encoded:>20} {bits:>10}")

        total_bits += bits
        pos += len(longest_match)
        step += 1

    print(f"Итого{total_bits:>50}")


# Тестирование
lzw_compress("IF_WE_CANNOT_DO_AS_WE_WOULD_WE_SHOULD_DO_AS_WE_CAN")