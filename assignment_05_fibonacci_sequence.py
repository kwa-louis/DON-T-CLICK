def generate_fibonacci(n):
    sequence = []
    a = 0
    b = 1
    for i in range(n):
        sequence.append(a)
        temp = a + b
        a = b
        b = temp
    return sequence


def is_fibonacci_number(number):
    if number < 0:
        return False
    a = 0
    b = 1
    while a <= number:
        if a == number:
            return True
        temp = a + b
        a = b
        b = temp
    return False


n = int(input("How many terms? "))
if n <= 0:
    print("Error: Number of terms must be a positive integer.")
else:
    sequence = generate_fibonacci(n)
    seq_str = ""
    for num in sequence:
        seq_str = seq_str + str(num) + " "
    print("Fibonacci sequence: " + seq_str.strip())

number = int(input("Enter a number to check: "))
if is_fibonacci_number(number):
    print(f"{number} is a Fibonacci number.")
else:
    print(f"{number} is NOT a Fibonacci number.")
