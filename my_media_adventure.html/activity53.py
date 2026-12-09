array = [7, 17, 23, 39, 57, 62, 80, 92]
n = len(array)
lo = 0
hi = n-1
target = 27
# while lo<=hi:
#     mid = (lo + hi)//2
#     if array[mid] == target:
#         print("Found at index ", mid)
#         break
#     elif array[mid] < target:
#         lo = mid + 1
#     else:
#         hi = mid-1
# print()


def binary(array,lo,hi,target,calls=0):
    calls+=1
    if lo > hi:
        return -1,calls
    mid = (lo + hi)//2
    if array[mid]==target:
        return mid, calls
    elif array[mid]<target:
        return binary(array,mid+1,hi,target,calls)
    else:
        return binary(array,lo,mid-1,target,calls)
result,calls=binary(array,0,n-1,target)
print("Index is ",result)
print("calls is", calls)