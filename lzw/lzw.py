from math import log2, ceil


class LZWEncoder:
    def __init__(self, input_str):
        self.input = input_str
        self.dictionary = {}
        self.next_code = 0
        self._init_dictionary()
        self.bit_length = 1
        self._update_bit_length()

    def _init_dictionary(self):
        # Инициализация в порядке появления символов
        seen = set()
        for char in self.input:
            if char not in seen:
                self.dictionary[char] = self.next_code
                self.next_code += 1
                seen.add(char)

    def _update_bit_length(self):
        required_bits = ceil(log2(self.next_code)) if self.next_code > 0 else 1
        self.bit_length = max(self.bit_length, required_bits)

    def _get_padded_bits(self, code):
        return bin(code)[2:].zfill(self.bit_length)

    def encode(self):
        current = ""
        step = 1
        total_bits = 0

        print("Шаг\t Словарь\t Номер слова\t Кодовые слова\t Затраты(бит)")

        for char in self.input:
            current_char = current + char
            if current_char in self.dictionary:
                current = current_char
                continue

            # Вывод кода
            code = self.dictionary[current]
            code_bits = self._get_padded_bits(code)
            code_len = len(code_bits)

            print(f" {step:<5} {current:<9} {code:>6} {code_bits:>20} {code_len:>10}")
            total_bits += code_len
            step += 1

            # Добавление новой последовательности
            self.dictionary[current_char] = self.next_code
            self.next_code += 1
            self._update_bit_length()

            current = char

        # Последний код
        if current:
            code = self.dictionary[current]
            code_bits = self._get_padded_bits(code)
            code_len = len(code_bits)
            print(f" {step:<5} {current:<9} {code:>6} {code_bits:>20} {code_len:>10}")
            total_bits += code_len

        print(f"Итого{total_bits:>50}")


# Тестовые данные
strings = [
    "IF_WE_CANNOT_DO_AS_WE_WOULD_WE_SHOULD_DO_AS_WE_CAN",
    "early_to_bed_and_early_to_rise_makes_a_man_wise",
    "can_you_can_a_can_as_a_canner_can_can_a_can?"
]

for s in strings:
    print(f"\nОбработка строки: {s}")
    encoder = LZWEncoder(s)
    encoder.encode()
    print("\n" + "=" * 80 + "\n")