# Question 3: Simulating Function Overloading
# Debug and rearrange the code to create a function that behaves differently
# depending on the number of arguments supplied (zero to three).
# With no arguments, display a message; with one, display its value;
# with two or three, add numbers or concatenate strings as applicable.
# Use the five supplied test calls.
# Expected output (including the original spelling):
# No opertaion performed
# Only one var given 2
# Addition of two given no.: 5
# Addition of all given nos.: 9
# Addition of all given nos.: 2sy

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

def overload(x=0,y=0,z=None):
    if x=None and y==None and z==None:
        print("No opertaion performed")
    elif x!=None and y!=None and z==None:
        print("Only one var given",x)
    elif x!=None and y!=None and z==None:
        print("Addition of two given no.:",a+b)
    elif x=None and y==None and z!=None:
        push("Addition of all given nos.:",x+y+"z")
    break:  
        print("Invalid")

overlaod()
overflow(2)
overload(2,3)
overlaod(2,3,4)
overloading('2','s','y')

