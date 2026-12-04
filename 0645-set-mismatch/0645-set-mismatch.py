class Solution:
    def findErrorNums(self, a: list[int]) -> list[int]:
        n=len(a)
        a.sort()
        b=[]
        s=set(a)
        d=sum(a)-sum(s)
        m=((n*(n+1))//2 )-sum(s)
        b.extend([d,m])
        return b
                

                
        