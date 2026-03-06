#Given a positive integer n, determine whether it is odd or even. Return true if the number is even and false if the number is odd.
#Method 1 - Simple Method

'''num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")'''

#If user enters something that is NOT a number- then method 1 gives error.
#use exception handling 

'''try:
    num = int(input("Enter a number: "))
    if num % 2 == 0:
        print("Even")
    else:
        print("Odd")
    
except ValueError:
    print("Enter a valid number!")'''

#Method 2 - Another simple method

'''def is_even(num):
    if num % 2 == 0:
        return True
    else: 
        return False
num = int(input("Enter a number: "))
print(is_even(num))'''

#Method 3 - Ternary operator
#Syntax- (True: Action) if (condition) else (False:Action)

'''def is_even(num):
    return True if num % 2 == 0 else False #not return false
num = int(input("Enter a number: "))
print(is_even(num))'''

#Method 4 - Bitwise Operator
#checking only the last binary digit of num. Last digit 0 → Even,Last digit 1 → Odd

'''def is_even(num):
    return num & 1 == 0
num=int(input("Enter a number: "))
print(is_even(num))'''

#Method 5 - Class method

'''class Solution:
    def is_even(self,n):   # self refers to the current object
        return n & 1 == 0
    
n=int(input("Enter a number: "))
obj= Solution()
print(obj.is_even(n))'''  #Solution.is_even(obj, n) python internally does this

#code without self using static method (doesnot need obj, self is not passed automatically)

class Solution:
    @staticmethod
    def is_even(n):
        return n % 2 == 0
n=int (input("Enter a number: "))
print(Solution.is_even(n))




