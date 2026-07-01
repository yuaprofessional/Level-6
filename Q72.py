#Question 72
#Write a function to reverse a number

#code
n = int(input("Num : "))
def rev(n):
    a = 0
    while n > 0:
        digit = n % 10
        a = a * 10 + digit
        n = n // 10
    return a
    

print(rev(n))
