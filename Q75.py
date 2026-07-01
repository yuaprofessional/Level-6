#Question 75
#Write a function to return sum of digits

#code
n = int(input("Num : "))
def sum(n):
    a = 0
    while n > 0:
        digit = n % 10
        a = a + digit
        n = n // 10
    return a
print(sum(n))