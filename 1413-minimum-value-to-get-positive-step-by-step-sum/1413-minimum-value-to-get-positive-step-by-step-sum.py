class Solution:
    def minStartValue(self, a: list[int]) -> int:
        n=len(a)
        pre=[0]*n
        for i in range(n):
            pre[i]=pre[i-1]+a[i]
        b=min(pre)
        if b<0:
            return abs(b)+1
        else:
            return 1