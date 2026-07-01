#Question 71
#Write a function to find maximum of two numbers

#code
a = int(input("Num1 : "))
b = int(input("Num2 : "))
def max(a,b):
    if(a > b):
        c = f"{a} is maximum"
        return c
    elif(a == b):
        d = f"{a} and {b} both are maximum"
        return d
    else:
        e = f"{b} is maximum"
        return e

print(max(a,b))
