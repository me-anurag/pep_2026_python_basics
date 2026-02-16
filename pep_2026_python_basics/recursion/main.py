# 1. Factorial of a number
# def factorial(n):
#     if n == 0 or n == 1:
#         return 1
#     return n * factorial(n - 1)

# print(factorial(5))

# 2. Fibonacci sequence up to n terms
# def fibonacci(n):
#     if n == 0:
#         return 0
#     elif n == 1:
#         return 1
#     return fibonacci(n - 1) + fibonacci(n - 2)

# for i in range(7):
#     print(fibonacci(i))

# 3. Sum of digits of a number
# def sum_digits(n):
#     if n == 0:
#         return 0
#     return n % 10 + sum_digits(n // 10)

# print(sum_digits(1234))

# 4. Reverse a string
# def reverse_string(s):
#     if s == "":
#         return ""
#     return s[-1] + reverse_string(s[:-1])

# print(reverse_string("Python"))

# 5. Check if a number is palindrome
# def is_palindrome(n, rev=0):
#     if n == 0:
#         return rev
#     return is_palindrome(n // 10, rev * 10 + n % 10)

# num = 121
# print(is_palindrome(num) == num)