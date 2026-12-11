# check if a number is palindrome or not

# approach
# simplest way is to reverse and compare
# another way is to treat like a string (but, too much inbuild stuff)

# time O(k), k->num digits in the num | space O(1), 1 extra num
def is_palindrome_number(x):
    if x < 0: return False
    temp = x
    rev = 0
    while temp:
        rev = rev * 10
        rev += temp % 10
        temp //= 10
    return rev == x

print(is_palindrome_number(12821))
print(is_palindrome_number(-12821))
print(is_palindrome_number(1))
