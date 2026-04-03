#use two passes, one from left to right, and one from  right to left to calculate product
#sample input(1,2,3,4)
#output 24, 12,8,6




a = [1,2,3,4]
n = len(a)

for i in range(n):
    prod = 1
    for j in range(n):
        if i != j:
            prod *= a[j]
    print(prod, end=" ")