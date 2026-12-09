names = ["Tara", "Sneha", "Sitara","sahasra","riya"]
scores = [66, 80, 97, 72, 74]
steps = 0
# for i in range(0,5):
#     steps+=1
#     if names[i]=="Tara":
#         print("the index of tara is:", i)
# print(steps)
flag = False
for i in range(0,5):
    for j in range(i+1,5):
        if scores[i]+scores[j]==146:
            print("found at index-",i,":",j)
            flag = True
            break
    if flag==True:
        break