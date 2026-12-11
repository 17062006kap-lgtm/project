def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def analyze_number(number):
    print(f"Ваше число: {number}")
    print("Положительное:", "да" if number > 0 else "нет")
    print("Чётное:", "да" if number % 2 == 0 else "нет")
    print("Делится на 3:", "да" if number % 3 == 0 else "нет")
    print("Делится на 5:", "да" if number % 5 == 0 else "нет")
    print("Простое:", "да" if is_prime(number) else "нет")
    print("Количество цифр:", len(str(abs(number))))


def main():
    try:
        number = int(input("Введите число: "))
    except ValueError:
        print("Ошибка: введите целое число.")
        return

    analyze_number(number)


if __name__ == "__main__":
    main()