class Solution:
    def subarraysDivByK(self, a: list[int], k: int) -> int:
        n=len(a)
        c=0
        pre=[0]*(n+1)
        d={}
        for i in range(n):
            pre[i+1]=pre[i]+a[i]
        for i in pre:
            r=i%k
            c+=d.get(r,0)
            d[r]=d.get(r,0)+1
        return c

        