class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:
        a=[0]*n
        for f,l,s in bookings:
            a[f-1]+=s
            if l <n:
                a[l]-=s
        for i in range(1,n):
            a[i]+=a[i-1]

        return a