n=52
print(bin(52)[2:])

count = 0
temp = n
while temp:
    count+=1
    if temp & 1:
        print(count,"set-bit")
    else:
        print(count,"zero-bit")
    temp>>=1
print(count)




