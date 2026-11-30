import math

def divdiff(f, arr):
    if len(arr) == 1:
        return f(arr[0])
    return (divdiff(f, arr[1:]) - divdiff(f, arr[:-1]))/(arr[-1] - arr[0])

def Newton(f, arr, x):
    sum = 0
    for k in range(len(arr)): # k=0,..., n
        product = 1
        for i in range(k): # i = 0,..., k-1
            product *= (x - arr[i])
        sum += divdiff(f, arr[:(k+1)]) * product
    return sum

f = lambda x: math.e**x
arr = [0,1,2]
x=0.25

print(Newton(f, arr, x))