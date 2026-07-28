def print_table(number):
    print(f"Multiplication Table for {number}:")
    for i in range(1, 13):
        ans = number * i
        print(f"{number}  x  {i:<2} =  {ans}")


def print_tables_up_to(n):
    for number in range(1, n + 1):
        print_table(number)
        if number != n:
            print("-----------------------------")


print("Part A — Single Table")
number = int(input("Enter a number: "))
print()
print_table(number)

print("\nPart B — Tables from 1 to N")
n = int(input("\nEnter N (print tables from 1 to N): "))
if n <= 0:
    print("Error: N must be a positive integer.")
else:
    print()
    print_tables_up_to(n)
