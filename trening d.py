import random
from декоратор import time_run

@time_run

def left(l):
    temp = l[0]
    for i in range(len(l) - 1):
        l[i] = l[i+1]
    ls[-1] = temp
    return l









ls =list(range(1,20000000))
# ls = [1,2,3,4,5]
print(left(ls)[:10])