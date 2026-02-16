# 1. Create source.txt and write data into it
# with open("source.txt", "w") as f:
#     f.write("Hello World\n")
#     f.write("Python File Handling\n")
#     f.write("Learning is fun\n")
#     f.write("Hello Python\n")
#     f.write("End of file\n")

# 2. Read entire file
# with open("source.txt", "r") as f:
#     data = f.read()
#     print(data)

# 3. Read file line by line
# with open("source.txt", "r") as f:
#     for line in f:
#         print(line.strip())

# 4. Read first 10 characters
# with open("source.txt", "r") as f:
#     data = f.read(10)
#     print(data)

# 5. Count number of lines
# with open("source.txt", "r") as f:
#     lines = f.readlines()
#     print(len(lines))

# 6. Count number of words
# with open("source.txt", "r") as f:
#     words = f.read().split()
#     print(len(words))

# 7. Count number of characters
# with open("source.txt", "r") as f:
#     data = f.read()
#     print(len(data))

# 8. Append new content to file
# with open("source.txt", "a") as f:
#     f.write("Appending new line\n")

# 9. Read file after appending
# with open("source.txt", "r") as f:
#     print(f.read())

# 10. Search for a word in file
# with open("source.txt", "r") as f:
#     data = f.read()
#     print("Python" in data)

# 11. Count occurrences of a word
# with open("source.txt", "r") as f:
#     data = f.read()
#     print(data.count("Hello"))

# 12. Copy content to another file copy.txt
# with open("source.txt", "r") as f:
#     data = f.read()

# with open("copy.txt", "w") as f:
#     f.write(data)

# 13. Read file using readlines()
# with open("source.txt", "r") as f:
#     lines = f.readlines()
#     print(lines)

# 14. Remove blank spaces from each line and print
# with open("source.txt", "r") as f:
#     for line in f:
#         print(line.strip())

# 15. Convert content to uppercase and print
# with open("source.txt", "r") as f:
#     data = f.read()
#     print(data.upper())

# 16. Replace a word and print result
# with open("source.txt", "r") as f:
#     data = f.read()

# data = data.replace("Hello", "Hi")
# print(data)

# 17. Find longest line in file
# with open("source.txt", "r") as f:
#     lines = f.readlines()

# longest = max(lines, key=len)
# print(longest)

# 18. Get file size in bytes
# import os
# size = os.path.getsize("source.txt")
# print(size)

# 19. Check if file exists
# import os
# print(os.path.exists("source.txt"))

# 20. Delete the file
# import os
# os.remove("source.txt")