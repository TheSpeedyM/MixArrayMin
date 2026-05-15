def minelement(a, size):
    temp = a[0]
    for i in range(1, size):
        temp = min(temp, a[i])
    return temp
def maxelement(a, size):
    temp = a[0]
    for i in range(1, size):
        temp = max(temp, a[i])
    return temp
a=[12, 10, 45, 67, 0.9999999999999999]
size = len(a)
print("Minimum element is ", minelement(a, size))
print("Maximum element is ", maxelement(a, size))