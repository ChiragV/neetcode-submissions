class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map={}
        for index,value in enumerate(nums): #loop through#
            valueToCheck =target-nums[index]
            if valueToCheck in map:
                # we found our other value
                return [map[valueToCheck],index]
            map[nums[index]]=index
        return []

