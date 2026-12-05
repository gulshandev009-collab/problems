class Solution:
    def largestAltitude(self, a: list[int]) -> int:
        n=len(a)
        pre=[0]*(n+1)
        for i in range(n):
            pre[i]=pre[i-1]+a[i]
        return (max(pre))
