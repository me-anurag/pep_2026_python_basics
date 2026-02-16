# 1. Create a simple iterator using iter() and next()
# lst = [1, 2, 3]
# it = iter(lst)
# print(next(it))
# print(next(it))
# print(next(it))

# 2. Iterate manually using while loop
# lst = [10, 20, 30]
# it = iter(lst)
# while True:
#     try:
#         print(next(it))
#     except StopIteration:
#         break

# 3. Create a custom iterator class
# class Numbers:
#     def __iter__(self):
#         self.num = 1
#         return self

#     def __next__(self):
#         if self.num <= 5:
#             val = self.num
#             self.num += 1
#             return val
#         else:
#             raise StopIteration

# obj = Numbers()
# for i in obj:
#     print(i)

# 4. Iterator for even numbers
# class Even:
#     def __iter__(self):
#         self.num = 2
#         return self

#     def __next__(self):
#         if self.num <= 10:
#             val = self.num
#             self.num += 2
#             return val
#         else:
#             raise StopIteration

# for i in Even():
#     print(i)

# 5. Use enumerate as iterator
# lst = ["a", "b", "c"]
# it = iter(enumerate(lst))
# print(next(it))
# print(next(it))

# 6. Reverse iteration using reversed()
# lst = [1, 2, 3, 4]
# it = iter(reversed(lst))
# print(next(it))
# print(next(it))

# 7. Create iterator for string
# s = "Python"
# it = iter(s)
# for ch in it:
#     print(ch)

# 8. Infinite iterator example
# class Infinite:
#     def __iter__(self):
#         self.num = 1
#         return self

#     def __next__(self):
#         val = self.num
#         self.num += 1
#         return val

# it = iter(Infinite())
# for i in range(5):
#     print(next(it))

# 9. Iterator using range
# it = iter(range(3))
# print(next(it))
# print(next(it))
# print(next(it))

# 10. Check if object is iterator
# lst = [1, 2, 3]
# it = iter(lst)
# print(hasattr(it, "__next__"))