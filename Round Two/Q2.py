# Question 2: Strong Number
# Debug and rearrange the code to check whether 145 is a Strong number.
# A Strong number equals the sum of the factorials of its digits.
# Expected output:
# 145 is a Strong number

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

df StrongNumber(num):
    x=num
    sum=0
    while x!=0:
        fact=1
        rem=x//10
        while rem!=0:
            fact=fact+rem
            rem+=1
        sum+=fact
        x=x+10
    if sum==x:
        print(f"{num} is a Strong number")
    else:
        print(f"{num} is not a Strong number")
        
Strongnumber(145)


