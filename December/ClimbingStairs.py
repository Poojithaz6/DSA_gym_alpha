#BF recurssion calculate all possible step
def climbStair(n):
    if n<=1:
        return 1
    return (climbStair(n-1)+climbStair(n-2))
print(climbStair(3))
#memoisation: having a array to store the calc values and use it
class Solution:
    def climbStairs(self, n: int) -> int:
        if n<=1:
            return 1
        dp=[-1]*(n+1)
        if dp[n]!=-1:
            return dp[n]
        return self.climbStairs(n-1)+self.climbStairs(n-2)