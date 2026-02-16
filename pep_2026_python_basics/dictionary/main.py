# 1. Create a dictionary and print it.
# d = {"name": "John", "age": 25}
# print(d)

# 2. Access a value using a key.
# d = {"name": "John", "age": 25}
# print(d["age"])

# 3. Access a value using get().
# d = {"name": "John", "age": 25}
# print(d.get("name"))

# 4. Add a new key-value pair.
# d = {"name": "John"}
# d["age"] = 30
# print(d)

# 5. Update multiple values using update().
# d = {"name": "John"}
# d.update({"age": 28, "city": "NY"})
# print(d)

# 6. Remove an item using pop().
# d = {"name": "John", "age": 25}
# d.pop("age")
# print(d)

# 7. Remove last inserted item using popitem().
# d = {"a": 1, "b": 2}
# d.popitem()
# print(d)

# 8. Delete a key using del.
# d = {"a": 1, "b": 2}
# del d["a"]
# print(d)

# 9. Get all keys using keys().
# d = {"a": 1, "b": 2}
# print(list(d.keys()))

# 10. Get all values using values().
# d = {"a": 1, "b": 2}
# print(list(d.values()))

# 11. Get all items using items().
# d = {"a": 1, "b": 2}
# print(list(d.items()))

# 12. Check if a key exists.
# d = {"a": 1, "b": 2}
# print("a" in d)

# 13. Clear all items using clear().
# d = {"a": 1, "b": 2}
# d.clear()
# print(d)

# 14. Create a dictionary using fromkeys().
# keys = ["a", "b", "c"]
# d = dict.fromkeys(keys, 0)
# print(d)

# 15. Loop through dictionary keys.
# d = {"a": 1, "b": 2}
# for key in d:
#     print(key)

# 16. Loop through dictionary values.
# d = {"a": 1, "b": 2}
# for value in d.values():
#     print(value)

# 17. Loop through dictionary items.
# d = {"a": 1, "b": 2}
# for key, value in d.items():
#     print(key, value)

# 18. Create dictionary using dictionary comprehension.
# d = {x: x * x for x in range(5)}
# print(d)

# 19. Merge two dictionaries.
# d1 = {"a": 1}
# d2 = {"b": 2}
# d3 = d1 | d2
# print(d3)

# 20. Sort dictionary by keys.
# d = {"b": 2, "a": 1, "c": 3}
# sorted_d = dict(sorted(d.items()))
# print(sorted_d)