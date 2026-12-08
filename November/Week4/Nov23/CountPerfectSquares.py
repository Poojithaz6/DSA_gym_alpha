#bs
def cps(n):
    left=0
    right=n
    while left<=right:
        mid=(left+right)//2
        if mid*mid<n:
            left=mid+1
        elif mid*mid>n:
            right=mid-1
        else:
            return mid-1
    return right
print(cps(10))