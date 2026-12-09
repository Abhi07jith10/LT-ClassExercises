list1 = [1,2,4]
list2 = [1,3,4]

new_list=[]
for i in list1:
    new_list.append(i)
for j in list2:
    new_list.append(j)
print(sorted(new_list))