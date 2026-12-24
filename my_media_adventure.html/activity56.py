# num = int(input("Enter the number"))
# def isprime(n):
#     isprime=True
#     for i in range(2,n):
#         if n%i==0:
#             isprime=False
#             break

#     if isprime==True and ispalindrome(n)==n:
#          print("palindromic prime number-",n)

# def ispalindrome(number):
#     original_number=number
#     reversed_number=0
#     while number>0:
#         digit = number % 10
#         reversed_number = reversed_number * 10 + digit
#         number //=10
#     return reversed_number
# for i in range(2,num+1):
#     isprime(i)

def SieveOfEratosthenes(num):
    prime = [True for i in range(num+1)]
    p=2
    while(p * p <= num):
        if (prime[p]==True):
            for i in range(p * p,num+1, p):
                prime[i] = False
        p +=1

    for p in range(2,num+1):
        if prime[p]:
            print(p)


num = int(input("Enter a number"))
SieveOfEratosthenes(num)







 