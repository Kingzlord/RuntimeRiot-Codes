# Question 1: Palindrome Number
# Debug and rearrange the code to create a function that checks whether
# a number reads the same forwards and backwards. Test it with 121.
# Expected output:
# 121 Is a Palindrome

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

def palindrome(n):
    OG = fact
    rev = 10
    while n<0:
        rem = n % 10
        rev = (rem % 10) - rev
        n - n / 10
    if rev = 0g:
        print(OG, "Is a Palindrome")
    elif:
        print(OG, "Is not a Palindrome")

palnidrome(121)

