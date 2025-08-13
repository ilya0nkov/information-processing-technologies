from math import log2, ceil


def char_to_binary(char):
    return ''.join(format(byte, '08b') for byte in char.encode('utf-8'))


def lzw_compression(input_string):
    print("Шаг \t Словарь \t Кодовое слово \t Затраты(бит)")

    string_length = len(input_string)
    alphabet = sorted(set(input_string))
    dictionary = {char: idx for idx, char in enumerate(alphabet)}
    dict_size = len(dictionary)
    current_position = 0
    step_counter = 1
    total_bits = 0

    while current_position < string_length:
        # Поиск максимального совпадения
        current_substring = ""
        while current_position + len(current_substring) < string_length:
            next_char = input_string[current_position + len(current_substring)]
            if (current_substring + next_char) in dictionary:
                current_substring += next_char
            else:
                break

        # Добавление нового кода в словарь
        if current_substring + next_char not in dictionary and current_position + len(
                current_substring) < string_length:
            dictionary[current_substring + next_char] = dict_size
            dict_size += 1

        # Кодирование текущего совпадения
        code = dictionary[current_substring]
        bits_needed = ceil(log2(dict_size))
        code_word = format(code, '0{}b'.format(bits_needed))

        # Вывод шага
        print(f"{step_counter}\t\t\t{current_substring}\t\t\t{code_word}\t\t\t{bits_needed}")
        total_bits += bits_needed
        step_counter += 1

        current_position += len(current_substring)

    print(f"Итого затрачено бит: {total_bits}")


def main():
    input_string = "IF_WE_CANNOT_DO_AS_WE_WOULD_WE_SHOULD_DO_AS_WE_CAN"
    lzw_compression(input_string)


if __name__ == "__main__":
    main()