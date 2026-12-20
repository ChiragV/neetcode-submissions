class Solution:
    def countPrefixSuffixPairs(self, words: List[str]) -> int:
         # so there are two problems : first find if prefix and sufix are there
        # if yes count it
        # loop through all strings
        count=0
        for i,j in enumerate(words):
            prefix_or_suffix=words[i]
            for j in range(i+1,len(words)) :
                target=words[j]
                if(target.startswith(prefix_or_suffix) and target.endswith(prefix_or_suffix)):
                    count+=1
        return count
       



        