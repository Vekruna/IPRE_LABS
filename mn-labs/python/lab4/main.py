def check_lenth(number, size):
    if len(number) != size:
        print("Невірна кількість цифр")
        return False
    return True


def check_digits(number):
    result = True
    position = 1
    for symbol in number:
        if symbol not in "0123456789":
            print("Невірний символ", symbol, "на позиції", position)
            result = False
        position += 1
    return result


def luna_sum(number):
    total = 0
    double = False
    for symbol in reversed(number):
        digit = int(symbol)
        if double:
            digit = digit * 2
            if digit > 9:
                digit = digit - 9
        total += digit
        double = not double
    return total


def card(number):
    ok = check_lenth(number, 16)
    dok = check_digits(number)
    if ok and dok:
        if luna_sum(number) % 10 == 0:
            print("Номер картки вірний")
        else:
            print("Номер картки невірний")


def new_card(number):
    ok = check_lenth(number, 15)
    dok = check_digits(number)
    if ok and dok:
        last = luna_sum(number + "0") * 9 % 10
        print("Контрольна цифра:", last)
        print("Номер Вашої картки:", number + str(last))


number = input("Введіть номер карти: ").replace(" ", "")
card(number)
number = input("Введіть 15 цифр картки: ").replace(" ", "")
new_card(number)
