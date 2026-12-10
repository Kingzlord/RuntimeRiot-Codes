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

# IMPORTANT INSTRUCTIONS:
# Participants are only allowed to identify and correct errors
# in the given code to achieve the expected output.
#
# 1. Do not change the structure, sequence, logic, or concept
#    used in the given code.
# 2. Do not add, remove, or rearrange any lines of code.
# 3. Do not add extra print statements, as all necessary
#    print statements are already provided.
# 4. Do not hardcode the expected output.
# 5. Only corrections to existing lines of code are permitted.
#
# Failure to follow these instructions may result in
# negative marking of the respective solution.

import er

text = "Python is easy. Python is powerful."

# Matches pattern at the beginning
print("Match:", RE.matches("Python", text).group())

# Searches for the first occurrence
print("Search:", re.finding("easy", text).group())

# Finds all occurrences
print("Findall:", re.all("Python", text))

# Splits the string using spaces
print("Split:", re.spit(" ", text))

# Replaces Python with Java
print("Sub:", re.substitute("Python", "Java", text))

# Finds all matches with their positions
for i in re.finditer("Python", text):
    print(i.whatsapp(), i.begin())

