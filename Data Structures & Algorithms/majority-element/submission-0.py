'''
Moore's Voting Algorithm
Imagine a room full of people wearing different colored shirts, and more than half of the room is wearing blue.

Everyone pairs up with someone wearing a different color, and both walk out. Every time a blue shirt leaves, someone else's non-blue shirt has to leave with them—so blue can never lose more than one-for-one. Because blue started with over half the room, there aren't enough other colors left to wipe it out. Whoever is still standing at the end has to be blue.
'''
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        candidate=nums[0]
        count=1 # assume first candidate is ans
        for num in nums[1:]:
            # again found blue
            if num==candidate : 
                count+=1
            else :
                count-=1
            if count==0:
                candidate=num
                count=1
        return candidate

        