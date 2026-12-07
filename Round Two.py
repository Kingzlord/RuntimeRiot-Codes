# This is going to be as hard as my dick

# Write a program to find out whether a number is a palindrome using function

# def palindrome(n):
#     OG = fact
#     rev = 10
#     while n<0:
#         rem = n % 10
#         rev = (rem % 10) - rev
#         n - n / 10
#     if rev = 0g:
#         print(OG, "Is a Palindrome")
#     elif:
#         print(OG, "Is not a Palindrome")

# palnidrome(121)

'''
def palindrome(n):
    og = n
    rev = 0
    while n>0:
        rem = n % 10
        rev = (rev * 10) + rem
        n = n // 10
    if rev == og:
        print(og, "Is a Palindrome")
    else:
        print(og, "Is not a Palindrome")
palindrome(121)
'''


#WAP to check if given number is a Strong Number
''' A strong number is a number whose value equals the sum of the factorials of its digits  '''

# df StrongNumber(num):
#     x=num
#     sum=0
#     while x!=0:
#         fact=1
#         rem=x//10
#         while rem!=0:
#             fact=fact+rem
#             rem+=1
#         sum+=fact
#         x=x+10
#     if sum==x:
#         print(f"{num} is a Strong number")
#     else:
#         print(f"{num} is not a Strong number")
        
# Strongnumber(145)


'''
def StrongNumber(num):
    x=num
    sum=0
    while x!=0:
        fact=1
        rem=x%10
        while rem!=0:
            fact=fact*rem
            rem-=1
        sum+=fact
        x=x//10
    if sum==num:
        print(f"{num} is a Strong number")
    else:
        print(f"{num} is not a Strong number")
        
StrongNumber(145)
'''


# Make a fucntion to demontrate the concept of Method Overloading in python:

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