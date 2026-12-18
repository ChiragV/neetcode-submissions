class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        mySet=set()
        for value in nums:
            if value in mySet:
                return True
            else:
                mySet.add(value)
        return False
         