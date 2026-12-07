arr = [
    [0, 6, 8, 9, 11],
    [20, 22, 28, 29, 31],
    [36, 38, 50, 61, 63],
    [64, 66, 100, 122, 128]
]
n=8
for i in arr:
    if n in i:
        print("yes")
        break
else:
        print("no")