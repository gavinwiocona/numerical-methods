import math

def Lagrange(f, arr, x):
    sum = 0
    for k in range(len(arr)):
        product = 1
        for i in range(len(arr)):
            if i != k:
                product *= (x - arr[i])/(arr[k]-arr[i])
        sum += f(arr[k]) * product
    return sum

f = lambda x: math.e**x
x = [0,1,2]
print(Lagrange(f, x, 0.25))