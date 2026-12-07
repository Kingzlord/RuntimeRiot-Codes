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

# def overload(x=0,y=0,z=None):
#     if x=None and y==None and z==None:
#         print("No opertaion performed")
#     elif x!=None and y!=None and z==None:
#         print("Only one var given",x)
#     elif x!=None and y!=None and z==None:
#         print("Addition of two given no.:",a+b)
#     elif x=None and y==None and z!=None:
#         push("Addition of all given nos.:",x+y+"z")
#     else:  
#         print("Invalid")

# overload()
# overflow(2)
# overload(2,3)
# overload(2,3,4)
# overloading('2','s','y')

'''
def overload(x=None,y=None,z=None):
    if x==None and y==None and z==None:
        print("No opertaion performed")
    elif x!=None and y==None and z==None:
        print("Only one var given",x)
    elif x!=None and y!=None and z==None:
        print("Addition of two given no.:",x+y)
    elif x!=None and y!=None and z!=None:
        print("Addition of all given nos.:",x+y+z)
    else:  
        print("Invalid")

overload()
overload(2)
overload(2,3)
overload(2,3,4)
overload('2','s','y')
'''