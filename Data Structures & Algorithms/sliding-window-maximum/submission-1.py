from collections import deque
from typing import List
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()
        output = []
        for right, num in enumerate(nums):
            while q and q[-1][0] <= num:
                q.pop()
            q.append((num, right))
            # 3. Evict the leftmost pair if its index slid outside [right - k + 1, right].
            if q[0][1] <= right - k:
                q.popleft()
            
            # 4. Once the window has size k, emit the max value directly
            if right >= k - 1:
                output.append(q[0][0])
            #print(q)
        return output
