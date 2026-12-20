# Question: Menu-Driven Number Theory & Pattern Suite
# Name: Nitish Kumar
# Roll Number: 10912
# Unit: 1
# Question Number: 1.1

def read_positive_int(message, minimum=1):
    while True:
        try:
            value = int(input(message))
            if value < minimum:
                print(f"Please enter a number >= {minimum}.")
            else:
                return value
        except ValueError:
            print("Invalid input! Please enter a whole number.")


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def primes_in_range(start, end):
    return [num for num in range(start, end + 1) if is_prime(num)]


def factorial(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def fibonacci_series(count):
    series = []
    a, b = 0, 1
    for _ in range(count):
        series.append(a)
        a, b = b, a + b
    return series


def is_armstrong(n):
    digits = str(n)
    power = len(digits)
    total = sum(int(d) ** power for d in digits)
    return total == n


def is_palindrome_number(n):
    return str(n) == str(n)[::-1]


def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def lcm(a, b):
    return a * b // gcd(a, b)


def is_perfect(n):
    if n < 2:
        return False
    total = 1
    for i in range(2, n // 2 + 1):
        if n % i == 0:
            total += i
    return total == n


def prime_factors(n):
    factors = []
    divisor = 2
    while n > 1:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    return factors


def digit_sum_and_reverse(n):
    digits = str(n)
    return sum(int(d) for d in digits), int(digits[::-1])


def right_triangle(rows):
    for i in range(1, rows + 1):
        print("* " * i)


def pyramid(rows):
    for i in range(1, rows + 1):
        print(" " * (rows - i) + "* " * i)


def inverted_pyramid(rows):
    for i in range(rows, 0, -1):
        print(" " * (rows - i) + "* " * i)


def diamond(rows):
    for i in range(1, rows + 1):
        print(" " * (rows - i) + "* " * i)
    for i in range(rows - 1, 0, -1):
        print(" " * (rows - i) + "* " * i)


def number_triangle(rows):
    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


def floyds_triangle(rows):
    number = 1
    for i in range(1, rows + 1):
        for _ in range(i):
            print(number, end=" ")
            number += 1
        print()


def pascals_triangle(rows):
    for i in range(rows):
        value = 1
        print(" " * (rows - i - 1) * 2, end="")
        for j in range(i + 1):
            print(f"{value:<4}", end="")
            value = value * (i - j) // (j + 1)
        print()


def number_theory_menu():
    while True:
        print("\n----- NUMBER THEORY MENU -----")
        print("1. Prime number check")
        print("2. Primes in a range")
        print("3. Factorial")
        print("4. Fibonacci series")
        print("5. Armstrong number check")
        print("6. Palindrome number check")
        print("7. GCD and LCM of two numbers")
        print("8. Perfect number check")
        print("9. Prime factorisation")
        print("10. Digit sum and reverse")
        print("0. Back to main menu")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            n = read_positive_int("Enter a number: ", 0)
            print(f"{n} is {'a prime' if is_prime(n) else 'NOT a prime'} number.")
        elif choice == "2":
            start = read_positive_int("Enter start of range: ", 0)
            end = read_positive_int("Enter end of range: ", start)
            print(f"Primes between {start} and {end}:", primes_in_range(start, end))
        elif choice == "3":
            n = read_positive_int("Enter a number (0-500): ", 0)
            if n > 500:
                print("Number too large, please use 500 or less.")
            else:
                print(f"{n}! = {factorial(n)}")
        elif choice == "4":
            count = read_positive_int("How many Fibonacci terms? ", 1)
            print("Fibonacci series:", fibonacci_series(count))
        elif choice == "5":
            n = read_positive_int("Enter a number: ", 0)
            print(f"{n} is {'an Armstrong' if is_armstrong(n) else 'NOT an Armstrong'} number.")
        elif choice == "6":
            n = read_positive_int("Enter a number: ", 0)
            print(f"{n} is {'a palindrome' if is_palindrome_number(n) else 'NOT a palindrome'}.")
        elif choice == "7":
            a = read_positive_int("Enter first number: ", 1)
            b = read_positive_int("Enter second number: ", 1)
            print(f"GCD({a}, {b}) = {gcd(a, b)}")
            print(f"LCM({a}, {b}) = {lcm(a, b)}")
        elif choice == "8":
            n = read_positive_int("Enter a number: ", 1)
            print(f"{n} is {'a perfect' if is_perfect(n) else 'NOT a perfect'} number.")
        elif choice == "9":
            n = read_positive_int("Enter a number (>= 2): ", 2)
            print(f"Prime factors of {n}:", prime_factors(n))
        elif choice == "10":
            n = read_positive_int("Enter a number: ", 0)
            total, reverse = digit_sum_and_reverse(n)
            print(f"Sum of digits = {total}, Reverse = {reverse}")
        elif choice == "0":
            break
        else:
            print("Invalid choice! Try again.")


def pattern_menu():
    while True:
        print("\n----- PATTERN MENU -----")
        print("1. Right-angled triangle")
        print("2. Pyramid")
        print("3. Inverted pyramid")
        print("4. Diamond")
        print("5. Number triangle")
        print("6. Floyd's triangle")
        print("7. Pascal's triangle")
        print("0. Back to main menu")

        choice = input("Enter your choice: ").strip()

        if choice == "0":
            break
        if choice not in {"1", "2", "3", "4", "5", "6", "7"}:
            print("Invalid choice! Try again.")
            continue

        rows = read_positive_int("Enter number of rows (1-20): ", 1)
        if rows > 20:
            print("Too many rows, please use 20 or fewer.")
            continue

        print()
        if choice == "1":
            right_triangle(rows)
        elif choice == "2":
            pyramid(rows)
        elif choice == "3":
            inverted_pyramid(rows)
        elif choice == "4":
            diamond(rows)
        elif choice == "5":
            number_triangle(rows)
        elif choice == "6":
            floyds_triangle(rows)
        elif choice == "7":
            pascals_triangle(rows)


def main():
    print("=" * 50)
    print("NUMBER THEORY & PATTERN SUITE")
    print("Nitish Kumar | Roll No. 10912")
    print("=" * 50)

    while True:
        print("\n===== MAIN MENU =====")
        print("1. Number Theory Tools")
        print("2. Pattern Printing")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            number_theory_menu()
        elif choice == "2":
            pattern_menu()
        elif choice == "0":
            print("Thank you! Goodbye.")
            break
        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()