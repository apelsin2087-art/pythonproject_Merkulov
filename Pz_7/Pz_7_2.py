# Дана строка, состоящая из русских слов, набранных заглавными буквами и
# разделенных пробелами (одним или несколькими). Вывести строку, содержащую
# эти же слова, разделенные одним пробелом и расположенные в алфавитном порядке.
def process_string():
    try:
        text = input("Введите строку из русских слов заглавными буквами: ")

        if not text.strip():
            raise ValueError("Строка не должна быть пустой.")

        words = text.split()
        allowed_chars = set("АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ")

        for word in words:
            if not set(word).issubset(allowed_chars):
                raise ValueError(
                    f"Слово '{word}' содержит недопустимые символы (нужны только русские заглавные буквы).")

    except ValueError as e:
        print(f"Ошибка ввода: {e}")
        return
    except Exception as e:
        print(f"Непредвиденная ошибка: {e}")
        return

    alphabet = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
    sorted_words = sorted(words, key=lambda w: [alphabet.index(char) for char in w])

    result = " ".join(sorted_words)
    print("Результат:", result)

if __name__ == "__main__":
    process_string()
