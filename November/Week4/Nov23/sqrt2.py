#sqrt: bf using while without recursion
class Solution:
    def mySqrt(self, x: int) -> int:
        if x<2:
            return x
        left=0
        right=x
        sqrt=0
        while left<=right:
            mid=(left+right)//2

            if mid*mid==x:
                return mid
            elif mid*mid<x:
                left=mid+1
                sqrt=mid
            else:
                right=mid-1
        return sqrt
#Newton's
class Solution:
    def mySqrt(self, x: int) -> int:
        if x<2:
            return x
        num=x
        while num*num>x:
            num=(num+(x//num))//2
        return num
'''
comparision:: binary search does log n but newtons loglogn
reduces ss quadratically
'''