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
# newton's method
def cps2(n):
    if n<=1:
        return 0
    x=n
    while x*x>n:
        x=(x+(n//x))//2
    if x*x==n:
        return x-1
    else:
        return x