nums=[1,2,3,4,5]
from functools import reduce
print((reduce(lambda a,b:a+b,nums)))