class Solution:
    def isLongPressedName(self, n: str, t: str) -> bool:
        i=0
        j=0
        while j<len(t):
            if i<len(n) and n[i]==t[j]:
                i+=1
                j+=1
            elif j>0 and t[j]==t[j-1]:
                j+=1
            else:
                return False
        return i==len(n)