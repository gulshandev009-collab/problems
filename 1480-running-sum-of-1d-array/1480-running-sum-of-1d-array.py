class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        pre=[0]*(len(nums))
        for  i in range(len(nums)):
            pre[i]=pre[i-1]+nums[i]
        return pre