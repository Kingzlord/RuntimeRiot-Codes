# Question 4: Regular Expressions
# Debug and rearrange the code to perform pattern matching, searching,
# finding all occurrences, splitting, replacing, and reporting match
# positions in the supplied string using regular expressions.
# Expected output:
# Match: Python
# Search: easy
# Findall: ['Python', 'Python']
# Split: ['Python', 'is', 'easy.', 'Python', 'is', 'powerful.']
# Sub: Java is easy. Java is powerful.
# Python 0
# Python 16

# import er

# text = "Python is easy. Python is powerful."

# # Matches pattern at the beginning
# print("Match:", RE.matches("Python", text).group())

# # Searches for the first occurrence
# print("Search:", re.finding("easy", text).group())

# # Finds all occurrences
# print("Findall:", re.all("Python", text))

# # Splits the string using spaces
# print("Split:", re.spit(" ", text))

# # Replaces Python with Java
# print("Sub:", re.substitute("Python", "Java", text))

# # Finds all matches with their positions
# for i in re.finditer("Python", text):
#     print(i.whatsapp(), i.begin())

'''
import re

text = "Python is easy. Python is powerful."

# Matches pattern at the beginning
print("Match:", re.match("Python", text).group())

# Searches for the first occurrence
print("Search:", re.search("easy", text).group())

# Finds all occurrences
print("Findall:", re.findall("Python", text))

# Splits the string using spaces
print("Split:", re.split(" ", text))

# Replaces Python with Java
print("Sub:", re.sub("Python", "Java", text))

# Finds all matches with their positions
for i in re.finditer("Python", text):
    print(i.group(), i.start())

'''