# 1. Simple lambda to add two numbers
# add = lambda x, y: x + y
# print(add(5, 3))

# 2. Lambda to square a number
# square = lambda x: x ** 2
# print(square(6))

# 3. Lambda to check even or odd
# even_odd = lambda x: "Even" if x % 2 == 0 else "Odd"
# print(even_odd(7))

# 4. Lambda with multiple arguments (max of three)
# maximum = lambda a, b, c: a if a > b and a > c else b if b > c else c
# print(maximum(5, 10, 7))

# 5. Lambda inside map() to double list elements
# lst = [1, 2, 3, 4]
# result = list(map(lambda x: x * 2, lst))
# print(result)

# 6. Lambda inside filter() to get even numbers
# lst = [1, 2, 3, 4, 5, 6]
# evens = list(filter(lambda x: x % 2 == 0, lst))
# print(evens)

# 7. Lambda inside reduce() to sum list elements
# from functools import reduce
# lst = [1, 2, 3, 4]
# total = reduce(lambda x, y: x + y, lst)
# print(total)

# 8. Lambda to sort a list of tuples by second element
# data = [(1, 5), (2, 3), (4, 1)]
# sorted_data = sorted(data, key=lambda x: x[1])
# print(sorted_data)

# 9. Lambda to return another lambda (closure)
# multiply = lambda x: (lambda y: x * y)
# result = multiply(5)(4)
# print(result)

# 10. Lambda for conditional expression
# grade = lambda marks: "Pass" if marks >= 50 else "Fail"
# print(grade(65))