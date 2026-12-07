# Question 2: Strong Number
# Debug and rearrange the code to check whether 145 is a Strong number.
# A Strong number equals the sum of the factorials of its digits.
# Expected output:
# 145 is a Strong number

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