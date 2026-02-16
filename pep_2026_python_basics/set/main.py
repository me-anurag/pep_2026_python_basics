# 1. Create a set and print it.
# s = {1, 2, 3}
# print(s)

# 2. Create a set from a list.
# lst = [1, 2, 2, 3, 4]
# s = set(lst)
# print(s)

# 3. Add an element using add().
# s = {1, 2, 3}
# s.add(4)
# print(s)

# 4. Add multiple elements using update().
# s = {1, 2}
# s.update([3, 4, 5])
# print(s)

# 5. Remove an element using remove().
# s = {1, 2, 3}
# s.remove(2)
# print(s)

# 6. Remove an element using discard().
# s = {1, 2, 3}
# s.discard(2)
# print(s)

# 7. Remove and return a random element using pop().
# s = {10, 20, 30}
# value = s.pop()
# print(value)
# print(s)

# 8. Clear all elements using clear().
# s = {1, 2, 3}
# s.clear()
# print(s)

# 9. Find union using union().
# a = {1, 2, 3}
# b = {3, 4, 5}
# c = a.union(b)
# print(c)

# 10. Find intersection using intersection().
# a = {1, 2, 3}
# b = {2, 3, 4}
# c = a.intersection(b)
# print(c)

# 11. Find difference using difference().
# a = {1, 2, 3}
# b = {2, 3, 4}
# c = a.difference(b)
# print(c)

# 12. Find symmetric difference.
# a = {1, 2, 3}
# b = {3, 4, 5}
# c = a.symmetric_difference(b)
# print(c)

# 13. Check subset using issubset().
# a = {1, 2}
# b = {1, 2, 3, 4}
# print(a.issubset(b))

# 14. Check superset using issuperset().
# a = {1, 2, 3, 4}
# b = {1, 2}
# print(a.issuperset(b))

# 15. Check if two sets are disjoint.
# a = {1, 2}
# b = {3, 4}
# print(a.isdisjoint(b))

# 16. Use intersection update.
# a = {1, 2, 3}
# b = {2, 3, 4}
# a.intersection_update(b)
# print(a)

# 17. Use difference update.
# a = {1, 2, 3}
# b = {2}
# a.difference_update(b)
# print(a)

# 18. Use symmetric difference update.
# a = {1, 2, 3}
# b = {3, 4}
# a.symmetric_difference_update(b)
# print(a)

# 19. Create a frozen set.
# fs = frozenset([1, 2, 3])
# print(fs)

# 20. Find length of a set.
# s = {1, 2, 3, 4, 5}
# print(len(s))