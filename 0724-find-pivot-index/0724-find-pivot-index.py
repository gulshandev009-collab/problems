class Solution:
    def pivotIndex(self, l: list[int]) -> int:
        n=len(l)
        pre1=[0]*n
        for i in range(n):
            pre1[i]=pre1[i-1]+l[i]
        pre1.append(0)
        for i in range(n):
            if pre1[i-1]==pre1[n-1]-pre1[i]:
                return i
        return -1
        

        