class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:

        # First find if it is decreasing
        # if increasing check inrecsing
        # else check decresing
        increase = None
        for i in range(0,len(nums)-1):
            if (nums[i]<nums[i+1]):
                increase=True
                break
            if(nums[i]<nums[i+1]):
                increase=False
                break

        for i in range(0,len(nums)-1):
            if(nums[i]>nums[i+1] and increase):
                print(str(nums[i])+":"+str(nums[i+1]))
                return False
            if(nums[i]<nums[i+1] and not increase):
                print(str(nums[i])+":"+str(nums[i+1]))
                return False
        return True
        