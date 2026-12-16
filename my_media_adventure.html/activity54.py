# n=7123
# temp=n
# length=len(str(n))
# sum=0
# while n>0:
#     rem=n%10
#     sum = sum+rem**length
#     n=n//10
# if temp==sum:
#     print("Armstrong")
# else:
#     print("Not armstrong")

n=243
for i in range(1,n+1):
    if n%i==0:
        print(i)