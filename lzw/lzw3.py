from math import log2, ceil


def char_to_binary(char):
    bytes_array = char.encode('utf-8')
    binary = ' '.join(format(byte, '08b') for byte in bytes_array)
    return binary


def lzw_compression(input_string):
    print(f"Шаг\t Словарь\t Номер слова\t Кодовые слова\t Затраты(бит)")

    string_length = len(input_string)
    alphabet = set(input_string)
    dictionary = []
    current_position = 0
    step_counter = 1
    total_bits = 0
    zero_padding_length = 0
    last_code_word = ''
    last_zero_padding_length = 0

    while current_position < string_length:
        match_length = 1
        if input_string[current_position] in dictionary and len(dictionary) > 0:
            count = 1
            current_substring = input_string[current_position]

            while current_position + count != string_length and current_substring in dictionary:
                current_substring += input_string[current_position + count]
                count += 1
                match_length = len(current_substring) - 1

            if len(current_substring) == 1:
                word_index = dictionary[:-1].index(current_substring) + 1
                binary_index = bin(dictionary[:-1].index(current_substring) + 1)[2:]
                zero_padding_length = ceil(log2(len(dictionary))) - len(binary_index)
                code_word = zero_padding_length * '0' + binary_index
            else:
                if dictionary[-1] != current_substring[:-1]:
                    word_index = dictionary[:-1].index(current_substring[:-1]) + 1
                    binary_index = bin(dictionary[:-1].index(current_substring[:-1]) + 1)[2:]
                    zero_padding_length = ceil(log2(len(dictionary))) - len(binary_index)
                    code_word = zero_padding_length * '0' + binary_index
                else:
                    word_index = dictionary.index(current_substring[:-1]) + 1
                    zero_padding_length = ceil(log2(len(dictionary)))
                    code_word = (zero_padding_length - last_zero_padding_length) * '0' + last_code_word
        else:
            word_index = 0
            current_substring = input_string[current_position]
            if current_position == 0:
                code_word = char_to_binary(input_string[current_position])
            else:
                zero_padding_length = ceil(log2(len(dictionary)))
                code_word = zero_padding_length * '0' + char_to_binary(input_string[current_position])

        last_zero_padding_length = zero_padding_length
        last_code_word = code_word
        current_position += match_length
        dictionary.append(current_substring)
        print(f" {step_counter:<5} {dictionary[step_counter - 1]:<9} {word_index:>6} {code_word:>20} {len(code_word):>10}")
        total_bits += len(code_word)
        step_counter += 1

    print(f"Итого{total_bits:>50}")


def main():
    input_string1 = "IF_WE_CANNOT_DO_AS_WE_WOULD_WE_SHOULD_DO_AS_WE_CAN_early_to_bed_and_early_to_rise_makes_a_man_wise_can_you_can_a_can_as_a_canner_can_can_a_can?"
    input_string2 = "early_to_bed_and_early_to_rise_makes_a_man_wise"
    input_string3 = "can_you_can_a_can_as_a_canner_can_can_a_can?"
    lzw_compression(input_string1)



if __name__ == "__main__":
    main()