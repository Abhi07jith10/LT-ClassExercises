# Input: arr[] = [10, 20, 30, 40, 50]
# Output: true
# Explanation: The given array is sorted.

# Input: arr[] = [90, 80, 100, 70, 40, 30]
# Output: false
# Explanation: The given array is not sorted.

# arr = [10, 20, 30, 40, 50]
# if arr==sorted(arr):
#     print("yes")
# else:
#     print("no")

#without sort method

nums= [10,20,30,40,50]
a=-1
b=-2
list=[]
for i in range(len(nums)-1):
    res=nums[a]-nums[b]
    print(res)
    a-=1
    b-=1
    



    



