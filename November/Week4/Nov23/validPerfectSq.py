#binary search(recursive)
class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        left=0
        right=num
        def bs(left,right):
            if left>right:
                return False
            mid=(left+right)//2
            if mid*mid==num:
                return True
            elif mid*mid<num:
                return bs(mid+1,right)
            else:
                return bs(left,mid-1)
        return bs(left,right)
''' checkkkk:
obj=Solution()
print(obj.isPerfectSquare(14))'''
#Newton's method
# x(new)=1/2(x+(n/x))
class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        if num<2:
            return True
        x=num
        while x*x>num:
            x=(x+(num//x))//2
        return x*x==num
