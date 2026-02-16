# 1. Simple generator function
# def gen():
#     yield 1
#     yield 2
#     yield 3

# for i in gen():
#     print(i)

# 2. Generator for square numbers
# def squares(n):
#     for i in range(n):
#         yield i * i

# for i in squares(5):
#     print(i)

# 3. Generator expression
# g = (i * 2 for i in range(5))
# for i in g:
#     print(i)

# 4. Fibonacci generator
# def fibonacci(n):
#     a, b = 0, 1
#     for _ in range(n):
#         yield a
#         a, b = b, a + b

# for i in fibonacci(7):
#     print(i)

# 5. Infinite generator
# def infinite():
#     n = 1
#     while True:
#         yield n
#         n += 1

# g = infinite()
# for i in range(5):
#     print(next(g))

# 6. Generator with conditional yield
# def even(n):
#     for i in range(n):
#         if i % 2 == 0:
#             yield i

# for i in even(10):
#     print(i)

# 7. Use next() with generator
# def gen():
#     yield "A"
#     yield "B"

# g = gen()
# print(next(g))
# print(next(g))

# 8. Send values to generator
# def gen():
#     x = yield
#     yield x * 2

# g = gen()
# next(g)
# print(g.send(5))

# 9. Generator returning values
# def gen():
#     yield 1
#     yield 2
#     return 3

# g = gen()
# for i in g:
#     print(i)

# 10. Convert generator to list
# def gen(n):
#     for i in range(n):
#         yield i

# g = gen(5)
# print(list(g))