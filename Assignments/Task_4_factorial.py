#Write a python funcion to calculate facotial of a number using recursion.

def factorial(n):
    if(n==0 or n==1):
        return 1
    else:
        return n*factorial(n-1)
num=int(input("Enter a number::"))
fact=factorial(num)
print(f"The factorial of {num} is {fact}")
        