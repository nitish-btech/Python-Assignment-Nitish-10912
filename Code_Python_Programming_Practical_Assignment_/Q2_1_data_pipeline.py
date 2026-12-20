# Name: Nitish Kumar
# Roll Number: 10912
# Unit: 2
# Question Number: 2.1

"""
Functional Data Pipeline & Recursive Toolkit
Part A: Functional data pipeline
Part B: Recursive toolkit
"""

from functools import reduce

# Part A: Functional data pipeline

STUDENTS = [
    ("Aarav", "CSE", 82, 19),
    ("Diya", "AIML", 91, 18),
    ("Rohan", "CSE", 47, 20),
    ("Sneha", "AIML", 68, 19),
    ("Kabir", "ECE", 35, 21),
    ("Meera", "AIML", 77, 18),
    ("Vikram", "ECE", 59, 20),
    ("Anjali", "CSE", 95, 19),
    ("Imran", "ECE", 88, 21),
    ("Pooja", "CSE", 52, 20),
]


def pipeline(data):
    print("Original data:")
    for row in data:
        print(" ", row)

    # Stage 1: Filter passed students
    passed = list(filter(lambda s: s[2] >= 40, data))
    print(f"\nStage 1 (filter marks >= 40): {len(passed)} students remain")

    # Stage 2: Add grace marks
    boosted = list(map(lambda s: (s[0], min(s[2] + 5, 100)), passed))
    print("Stage 2 (map +5 grace marks):", boosted)

    # Stage 3: Sort by marks
    ranked = sorted(boosted, key=lambda s: s[1], reverse=True)
    print("Stage 3 (sorted by marks desc):")

    for rank, (name, marks) in enumerate(ranked, start=1):
        print(f"   {rank}. {name:<8} {marks}")

    # Stage 4: Calculate total and average
    total = reduce(lambda acc, s: acc + s[1], ranked, 0)
    average = total / len(ranked)
    print(f"Stage 4 (reduce): total = {total}, average = {average:.2f}")

    # Stage 5: Above average students
    above_average = [name for name, marks in ranked if marks >= average]
    print("Stage 5 (above average):", above_average)

    # Stage 6: Department averages
    departments = {s[1] for s in data}
    dept_avg = {
        dept: round(
            sum(s[2] for s in data if s[1] == dept) /
            len([s for s in data if s[1] == dept]), 2
        )
        for dept in sorted(departments)
    }
    print("Stage 6 (department averages):", dept_avg)

    # Stage 7: Any and all checks
    print("Stage 7: any student scored 90+ ->",
          any(s[2] >= 90 for s in data))
    print("         all students aged 18+ ->",
          all(s[3] >= 18 for s in data))

    # Stage 8: Zip and enumerate
    names = [s[0] for s in data]
    marks = [s[2] for s in data]
    print("Stage 8 (zip):", list(zip(names, marks))[:3], "...")


def custom_pipeline():
    raw = input("Enter numbers separated by spaces: ").split()

    try:
        numbers = [int(x) for x in raw]
    except ValueError:
        print("Invalid input! Only whole numbers are allowed.")
        return

    if not numbers:
        print("No numbers entered.")
        return

    evens = list(filter(lambda x: x % 2 == 0, numbers))
    squares = list(map(lambda x: x ** 2, numbers))
    total = reduce(lambda a, b: a + b, numbers)
    product = reduce(lambda a, b: a * b, numbers)
    largest = reduce(lambda a, b: a if a > b else b, numbers)

    print("Even numbers :", evens)
    print("Squares      :", squares)
    print("Sum          :", total)
    print("Product      :", product)
    print("Largest      :", largest)
    print("Sorted (desc):", sorted(numbers, reverse=True))


# Part B: Recursive toolkit

def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


def fibonacci(n):
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def power(base, exponent):
    if exponent == 0:
        return 1
    return base * power(base, exponent - 1)


def sum_of_digits(n):
    if n < 10:
        return n
    return n % 10 + sum_of_digits(n // 10)


def reverse_string(text):
    if len(text) <= 1:
        return text
    return reverse_string(text[1:]) + text[0]


def is_palindrome(text):
    text = text.replace(" ", "").lower()

    if len(text) <= 1:
        return True

    if text[0] != text[-1]:
        return False

    return is_palindrome(text[1:-1])


def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)


def binary_search(items, target, low, high):
    if low > high:
        return -1

    mid = (low + high) // 2

    if items[mid] == target:
        return mid

    if items[mid] < target:
        return binary_search(items, target, mid + 1, high)

    return binary_search(items, target, low, mid - 1)


def flatten(nested):
    result = []

    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)

    return result


def to_binary(n):
    if n < 2:
        return str(n)
    return to_binary(n // 2) + str(n % 2)


def tower_of_hanoi(n, source, helper, target, moves):
    if n == 1:
        moves.append(f"Move disk 1 from {source} to {target}")
        return

    tower_of_hanoi(n - 1, source, target, helper, moves)
    moves.append(f"Move disk {n} from {source} to {target}")
    tower_of_hanoi(n - 1, helper, source, target, moves)


def read_int(message, minimum=0):
    while True:
        try:
            value = int(input(message))

            if value < minimum:
                print(f"Enter a number >= {minimum}.")
            else:
                return value

        except ValueError:
            print("Invalid input! Enter a whole number.")


def recursive_toolkit():
    while True:
        print("\n----- RECURSIVE TOOLKIT -----")
        print("1. Factorial")
        print("2. Fibonacci (nth term and series)")
        print("3. Power (base ^ exponent)")
        print("4. Sum of digits")
        print("5. Reverse a string")
        print("6. Palindrome check")
        print("7. GCD of two numbers")
        print("8. Binary search")
        print("9. Flatten a nested list (demo)")
        print("10. Decimal to binary")
        print("11. Tower of Hanoi")
        print("0. Back")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            n = read_int("Enter n (0-900): ")
            if n > 900:
                print("Too large for recursion depth.")
            else:
                print(f"{n}! = {factorial(n)}")

        elif choice == "2":
            n = read_int("Enter n (0-30): ")
            if n > 30:
                print("Too large, plain recursion is slow. Use 30 or less.")
            else:
                print(f"Fibonacci({n}) = {fibonacci(n)}")
                print("Series:", [fibonacci(i) for i in range(n + 1)])

        elif choice == "3":
            base = read_int("Enter base: ", -1000)
            exp = read_int("Enter exponent (>= 0): ")
            print(f"{base} ^ {exp} = {power(base, exp)}")

        elif choice == "4":
            n = read_int("Enter a number: ")
            print("Sum of digits =", sum_of_digits(n))

        elif choice == "5":
            text = input("Enter a string: ")
            print("Reversed:", reverse_string(text))

        elif choice == "6":
            text = input("Enter a string: ")
            print("Palindrome!" if is_palindrome(text)
                  else "Not a palindrome.")

        elif choice == "7":
            a = read_int("Enter first number: ", 1)
            b = read_int("Enter second number: ", 1)
            print(f"GCD = {gcd(a, b)}")

        elif choice == "8":
            raw = input("Enter sorted numbers separated by spaces: ").split()

            try:
                items = [int(x) for x in raw]
            except ValueError:
                print("Invalid input!")
                continue

            if items != sorted(items):
                print("The list must be sorted in ascending order.")
                continue

            target = read_int("Enter number to search: ", -10**9)
            index = binary_search(items, target, 0, len(items) - 1)

            print(f"Found at index {index}" if index != -1
                  else "Not found.")

        elif choice == "9":
            sample = [1, [2, [3, 4]], [5, [6, [7, 8]]], 9]
            print("Nested :", sample)
            print("Flat   :", flatten(sample))

        elif choice == "10":
            n = read_int("Enter a decimal number: ")
            print(f"Binary of {n} = {to_binary(n)}")

        elif choice == "11":
            n = read_int("Enter number of disks (1-6): ", 1)

            if n > 6:
                print("Please use 6 or fewer disks.")
                continue

            moves = []
            tower_of_hanoi(n, "A", "B", "C", moves)

            for step, move in enumerate(moves, start=1):
                print(f" {step}. {move}")

            print(f"Total moves = {len(moves)}")

        elif choice == "0":
            break

        else:
            print("Invalid choice! Try again.")


def main():
    print("=" * 50)
    print(" FUNCTIONAL DATA PIPELINE & RECURSIVE TOOLKIT")
    print(" Nitish Kumar | Roll No. 10912")
    print("=" * 50)

    while True:
        print("\n===== MAIN MENU =====")
        print("1. Run student data pipeline (sample dataset)")
        print("2. Run pipeline on my own numbers")
        print("3. Recursive toolkit")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            pipeline(STUDENTS)
        elif choice == "2":
            custom_pipeline()
        elif choice == "3":
            recursive_toolkit()
        elif choice == "0":
            print("Thank you! Goodbye.")
            break
        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()