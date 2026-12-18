class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map={}
        for index,value in enumerate(nums):
            tocheck=target-nums[index]
            if(tocheck in map):
                return[map[tocheck],index]
            map[nums[index]]=index
            
        return []

        