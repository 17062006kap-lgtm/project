import math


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


def is_perfect_square(n):
    if n < 0:
        return False
    root = math.isqrt(n)
    return root * root == n


def analyze_number(number):
    print(f"Ваше число: {number}")
    print("Положительное:", "да" if number > 0 else "нет")
    print("Чётное:", "да" if number % 2 == 0 else "нет")
    print("Делится на 3:", "да" if number % 3 == 0 else "нет")
    print("Делится на 5:", "да" if number % 5 == 0 else "нет")
    print("Простое:", "да" if is_prime(number) else "нет")
    print("Количество цифр:", len(str(abs(number))))
    print("Полный квадрат:", "да" if is_perfect_square(number) else "нет")


def read_number():
    while True:
        try:
            return int(input("Введите число: "))
        except ValueError:
            print("Ошибка: введите целое число.")


def ask_continue():
    while True:
        answer = input("Проверить ещё одно число? (да/нет): ").strip().lower()
        if answer in ("да", "нет"):
            return answer == "да"
        print("Пожалуйста, введите 'да' или 'нет'.")


def main():
    while True:
        number = read_number()
        analyze_number(number)
        if not ask_continue():
            print("Работа программы завершена.")
            break


if __name__ == "__main__":
    main()