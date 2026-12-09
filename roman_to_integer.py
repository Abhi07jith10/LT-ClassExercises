# I             1
# V             5
# X             10
# L             50
# C             100
# D             500
# M             1000

roman="MCMXCIV"
total=0
if "I" in roman:
    count=roman.count("I")
    total+=count


if "V" in roman:
    count=roman.count("V")
    total+=5*count
if "X" in roman:
    count=roman.count("X")
    total+=10*count
if "L" in roman:
    count=roman.count("L")
    total+=50*count
if "C" in roman:
    count=roman.count("C")
    total+=100*count
if "D" in roman:
    count=roman.count("D")
    total+=500*count
if "M" in roman:
    count=roman.count("M")
    total+=1000*count

if "IV" in roman:
    total=total-(2*roman.count("IV"))
if "IX" in roman:
    total=total-(2*roman.count("IX"))
if "XL" in roman:
    total=total-(20*roman.count("XL"))
if "XC" in roman:
    total=total-(20*roman.count("XL"))
if "XC" in roman:
    total=total-(20*roman.count("XC"))
if "CD" in roman:
    total=total-(200*roman.count("CD"))
if "CM" in roman:
    total=total-(200*roman.count("CM"))


print(total)
