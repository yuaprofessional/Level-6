#Question 69
#Write a function to find factorial

#code
N = int(input("Num : "))


def fact(N):
    F = 1
    for i in range(N,0,-1):
        F = i * F
    return F
print(fact(N))