class Solution:
    def returnToBoundaryCount(self, a: List[int]) -> int:
        n=len(a)
        pre=[0]*(n+1)
        c=0
        for i in range(n):
            pre[i]=pre[i-1]+a[i]
        for i in range(n):
            if pre[i]==0:
                c+=1
        return c
        