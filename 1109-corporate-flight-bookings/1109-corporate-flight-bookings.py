class Solution:
    def corpFlightBookings(self, b: list[list[int]], n: int) -> list[int]:
        a=[0]*(n+2)
        for l,r,v in b:
            a[l]+=v
            a[r+1]-=v
        for i in range(1,n+1):
            a[i]+=a[i-1]
        return a[1:n+1]