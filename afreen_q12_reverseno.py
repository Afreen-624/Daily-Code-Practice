#You are given an integer n.Your task is to reverse the digits, ensuring that the reversed number has no leading zeroes.

#Method 1 - slicing 

# n=int(input("Enter a number: "))
# rev=int (str(n)[::-1])     # n->str slicing can be done only in str/list/tuple. str->int to remove leading zeros automatically 
# print("Reversed number: ",rev)


#Method 2 - using while loop(most preferred- no string conversion)

# n = int(input("Enter a number: "))
# rev = 0
# while n > 0:
#     digit = n % 10    # extract last digit
#     rev = rev * 10 + digit
#     n = n // 10       # remove last digit
# print("Reversed number:", rev)

#Method 3 - Using recursion

# def reverse(n, rev=0):
#     if n == 0:
#         return rev
#     return reverse(n//10, rev*10 + n%10)
# n = int(input("Enter a number: "))
# print("Reversed number:", reverse(n))

#Method 4 - Using list reverse
# n = int(input("Enter a number: "))
# digits = list(str(n))
# digits.reverse()
# rev = int("".join(digits))
# print("Reversed number:", rev)

#Method 5 - Using reversed function
n = int(input("Enter a number: "))
rev = int("".join(reversed(str(n))))
print("Reversed number:", rev)