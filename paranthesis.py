# Input: n = 3
# Output: ["((()))","(()())","(())()","()(())","()()()"]

n=3
left=""
right=""
for i in range(n):
    left+="("
    right+=")"
print(left+right)