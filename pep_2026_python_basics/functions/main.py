# 1. Write a function to print "Hello, World!"
# def greet():
#     print("Hello, World!")

# greet()

# 2. Write a function that takes a name as parameter and prints a greeting.
# def greet(name):
#     print("Hello", name)

# greet("Alice")

# 3. Write a function that returns the sum of two numbers.
# def add(a, b):
#     return a + b

# result = add(5, 3)
# print(result)

# 4. Write a function to check if a number is even or odd.
# def check_even_odd(num):
#     if num % 2 == 0:
#         return "Even"
#     else:
#         return "Odd"

# print(check_even_odd(7))

# 5. Write a function to calculate the factorial of a number using recursion.
# def factorial(n):
#     if n == 0 or n == 1:
#         return 1
#     return n * factorial(n - 1)

# print(factorial(5))

# 6. Write a function that finds the maximum number in a list.
# def find_max(lst):
#     maximum = lst[0]
#     for num in lst:
#         if num > maximum:
#             maximum = num
#     return maximum

# print(find_max([4, 8, 1, 9, 3]))

# 7. Write a function that returns the Fibonacci sequence up to n terms.
# def fibonacci(n):
#     sequence = []
#     a, b = 0, 1
#     for _ in range(n):
#         sequence.append(a)
#         a, b = b, a + b
#     return sequence

# print(fibonacci(7))

# 8. Write a function using default arguments.
# def power(base, exponent=2):
#     return base ** exponent

# print(power(5))
# print(power(5, 3))

# 9. Write a function that accepts variable number of arguments and returns their sum.
# def sum_all(*args):
#     total = 0
#     for num in args:
#         total += num
#     return total

# print(sum_all(1, 2, 3, 4, 5))

# 10. Write a lambda function to sort a list of tuples based on the second value.
# data = [(1, 5), (2, 3), (4, 1), (3, 2)]
# sorted_data = sorted(data, key=lambda x: x[1])
# print(sorted_data)