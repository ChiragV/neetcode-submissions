class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxValue=nums[0]
        currSum=0

        for n in nums:
            currSum=max(currSum,0)
            currSum=currSum+n
            maxValue=max(maxValue,currSum)
        return maxValue        