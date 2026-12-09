#BF:
class Solution:
    def numSquares(self, n: int) -> int:
        ps=[x*x for x in range(1,int(n**0.5)+1)]
        ans=float('inf')
        if n==0:
            return 0
        for i in ps:
            if i<=n:
                ans=min(ans,1+self.numSquares(n-i))
        return ans
#DP:memo
class Solution:
    def numSquares(self, n: int) -> int:

        ps=[x*x for x in range(1,int(n**0.5)+1)]
        dp=[-1]*(n+1)
        def minCount(remain,arr):
            if remain==0:
                return 0

            if arr[remain]!=-1:
                return arr[remain]
            ans=float('inf')
            for i in ps:
                if i<=remain:
                    ans=min(ans,1+minCount(remain-i,arr))
                    arr[remain]=ans
            return arr[remain]
        return minCount(n,dp)