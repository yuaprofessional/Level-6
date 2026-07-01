#Question 70
#Write a function to check prime number

#code
N = int(input("Num : "))

def prime(N):
    if N <= 1:
        return "Not a prime number"

    for i in range(2, N):
        if N % i == 0:
            return "Not a prime number"

    return "Prime Number"
print(prime(N))