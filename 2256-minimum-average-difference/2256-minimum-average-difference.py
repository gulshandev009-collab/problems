class Solution:
    def minimumAverageDifference(self, a: list[int]) -> int:
        n=len(a)
        pre=[0]*n
        for i in range(n):
            pre[i]=pre[i-1]+a[i] if i>0 else a[i]
        li=[]
        for i in range(n):
            l=pre[i]//(i + 1)
            if i==n-1:
                r=0
            else: 
                r=(pre[-1]-pre[i])//(n-i-1)
            li.append(abs(l-r))
        ans=min(li)
        return li.index(ans)