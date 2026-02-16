# 1. Right Triangle
# for i in range(1, 6):
#     print("*" * i)

# 2. Inverted Right Triangle
# for i in range(5, 0, -1):
#     print("*" * i)

# 3. Square Pattern
# for i in range(5):
#     print("*" * 5)

# 4. Pyramid
# n = 5
# for i in range(n):
#     print(" " * (n - i - 1) + "*" * (2 * i + 1))

# 5. Inverted Pyramid
# n = 5
# for i in range(n):
#     print(" " * i + "*" * (2 * (n - i) - 1))

# 6. Diamond
# n = 5
# for i in range(n):
#     print(" " * (n - i - 1) + "*" * (2 * i + 1))
# for i in range(n - 2, -1, -1):
#     print(" " * (n - i - 1) + "*" * (2 * i + 1))

# 7. Hollow Square
# n = 5
# for i in range(n):
#     if i == 0 or i == n - 1:
#         print("*" * n)
#     else:
#         print("*" + " " * (n - 2) + "*")

# 8. Hollow Pyramid
# n = 5
# for i in range(n):
#     if i == n - 1:
#         print("*" * (2 * n - 1))
#     elif i == 0:
#         print(" " * (n - 1) + "*")
#     else:
#         print(" " * (n - i - 1) + "*" + " " * (2 * i - 1) + "*")



# 9. Left Triangle
# n = 5
# for i in range(1, n + 1):
#     print(" " * (n - i) + "*" * i)



# 10. Butterfly Pattern
# n = 5
# for i in range(1, n + 1):
#     print("*" * i + " " * (2 * (n - i)) + "*" * i)
# for i in range(n, 0, -1):
#     print("*" * i + " " * (2 * (n - i)) + "*" * i)



#alphabet patterns

# 1. Alphabet Right Triangle
# for i in range(65, 70):
#     print(chr(i) * (i - 64))

# 2. Sequential Alphabet Triangle
# n = 5
# for i in range(n):
#     for j in range(i + 1):
#         print(chr(65 + j), end="")
#     print()

# 3. Reverse Alphabet Triangle
# n = 5
# for i in range(n, 0, -1):
#     for j in range(i):
#         print(chr(65 + j), end="")
#     print()

# 4. Alphabet Pyramid
# n = 5
# for i in range(n):
#     print(" " * (n - i - 1), end="")
#     for j in range(i + 1):
#         print(chr(65 + j), end="")
#     for j in range(i - 1, -1, -1):
#         print(chr(65 + j), end="")
#     print()

# 5. Continuous Alphabet Pattern
# n = 5
# ch = 65
# for i in range(n):
#     for j in range(i + 1):
#         print(chr(ch), end="")
#         ch += 1
#     print()

