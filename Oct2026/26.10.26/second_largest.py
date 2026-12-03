#wap to get the second largest num from the list

num=[1,5,2,7,10,2,9]

largest=num[0]

second_largest=num[0]

for i in num:
    if i>largest:
        second_largest=largest
        largest=i
    elif i<largest and (second_largest==largest or i>second_largest):
        second_largest=i

print(second_largest)  # 9