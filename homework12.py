ukr_low = "абвгдеєжзиіїйклмнопрстуфхцчшщьюя"
ukr_up = "АБВГДЕЄЖЗИІЇЙКЛМНОПРСТУФХЦЧШЩЬЮЯ"

eng_low = "abcdefghijklmnopqrstuvwxyz"
eng_up = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def caesar(text, key):
    result = ""

    for symbol in text:
        if symbol in ukr_low:
            position = ukr_low.index(symbol)
            result += ukr_low[(position + key) % len(ukr_low)]

        elif symbol in ukr_up:
            position = ukr_up.index(symbol)
            result += ukr_up[(position + key) % len(ukr_up)]

        elif symbol in eng_low:
            position = eng_low.index(symbol)
            result += eng_low[(position + key) % len(eng_low)]

        elif symbol in eng_up:
            position = eng_up.index(symbol)
            result += eng_up[(position + key) % len(eng_up)]

        else:
            result += symbol

    return result


text = input("Введіть повідомлення: ")
key = int(input("Введіть ключ: "))

encrypted = caesar(text, key)

print("Зашифроване повідомлення:", encrypted)