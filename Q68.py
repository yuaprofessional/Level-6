#Question 68
#Write a function to check even or odd

#code
n = int(input(" Num : "))
def status(n):
    if(n%2 == 0):
        a = "Even"
        return a
    else: 
        b = "Odd"
        return b
    
print(status(n))