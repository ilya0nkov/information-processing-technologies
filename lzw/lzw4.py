from math import log2, ceil


def lzw_compression(input_str):
    # Инициализация словаря начальными символами
    initial_chars = sorted(set(input_str))
    dictionary = {char: i for i, char in enumerate(initial_chars)}
    next_code = len(dictionary)
    current_phrase = ""
    result_codes = []
    total_bits = 0

    print("Шаг\tФраза\tКод\tБиты")

    for char in input_str:
        current_phrase += char
        if current_phrase not in dictionary:
            # Кодируем предыдущую фразу (до добавления нового символа)
            prev_phrase = current_phrase[:-1]
            code = dictionary[prev_phrase]

            # Размер словаря ДО добавления новой фразы
            bits = ceil(log2(len(dictionary)))
            total_bits += bits

            # Добавляем запись в результаты
            result_codes.append((prev_phrase, code, bits))
            print(f"{len(result_codes)}\t{prev_phrase}\t{code}\t{bits}")

            # Добавляем новую фразу в словарь
            dictionary[current_phrase] = next_code
            next_code += 1

            # Начинаем новую фразу с текущего символа
            current_phrase = char

    # Обработка последней фразы
    if current_phrase:
        code = dictionary[current_phrase]
        bits = ceil(log2(len(dictionary)))
        result_codes.append((current_phrase, code, bits))
        print(f"{len(result_codes)}\t{current_phrase}\t{code}\t{bits}")
        total_bits += bits

    print(f"Итого бит: {total_bits}")
    return result_codes


# Тестирование на строке "ABAB"
input_string = "IF_WE_CANNOT_DO_AS_WE_WOULD_WE_SHOULD_DO_AS_WE_CAN"
codes = lzw_compression(input_string)