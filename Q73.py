#Question 73
#Write a function to find palindrome

#code
n = int(input("Num : "))
def rev(n):
    b = n
    a = 0
    while n > 0:
        digit = n % 10
        a = a * 10 + digit
        n = n // 10
    if(a == b ):
        return("It is a palindrome")
    else:
        return("It is not a palinrome")
    

print(rev(n))
