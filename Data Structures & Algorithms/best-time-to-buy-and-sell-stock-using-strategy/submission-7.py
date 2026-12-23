''' simple way
        def maxProfit(self, prices: List[int], strategy: List[int], k: int) -> int:
        profit=0
        for i in range(0,len(prices)):
            profit=profit+prices[i]*strategy[i]
            str1=str(prices[i])+':'+str(strategy[i])+':'+str(profit)
            #print(str1)
        # Step 2: try every window
        half = k // 2
        best_gain = 0   # 0 means "don't modify"
        #print('*******************')
        for start in range(len(prices)-k+1):
            old_value = 0
            new_value = 0
            for i in range(start, start + k):
                old_value += prices[i] * strategy[i]   # what this day used to give
                if i >= start + half:                  # second half → sell
                    new_value += prices[i]
                #print(str(prices[i])+':'+str(strategy[i])+':'+str(old_value)+":"+str(i)+":"+str(new_value))
            gain = new_value - old_value
            best_gain = max(best_gain, gain)
            
        return profit + best_gain
        '''

class Solution:
    def maxProfit(self, prices: List[int], strategy: List[int], k: int) -> int:
        n=len(prices)
        half =k//2
        # Build multiplied and both prefix arrays: O(n), done once
        original_multiplied = [prices[i] * strategy[i] for i in range(n)]
        #for i in prices:
         #   original_multiplied = [prices[i] * strategy[i] for i in range(n)]
        #print('Multiplied:',original_multiplied)
        prefix_before_day_i_OM = [0] * (n + 1)
        prices_before_day_i = [0] * (n + 1)
        
        for i in range(n):
            prefix_before_day_i_OM[i + 1] = prefix_before_day_i_OM[i] + original_multiplied[i]
            prices_before_day_i[i + 1] = prices_before_day_i[i] + prices[i]
        #print('prefix_before_day_i_OM:',prefix_before_day_i_OM)
        #print('prices_before_day_i:',prices_before_day_i)

        # Original total: O(1)
        original_total = prefix_before_day_i_OM[n]
        best = original_total            # no change is allowed too
        print('best:',best)
         # Try every window starting at day l
        for l in range(n - k + 1):
            r = l + k                    # window is days l to r-1

            # Old window (red): O(1)
            old_window = prefix_before_day_i_OM[r] - prefix_before_day_i_OM[l]

            # New window (green): first half -> hold -> 0,
            # second half -> sell -> their prices: O(1)
            new_window = prices_before_day_i[r] - prices_before_day_i[l + half]

            # Swap the window out and the new one in: O(1)
            new_total = original_total - old_window + new_window
            best = max(best, new_total)

        return best

        
