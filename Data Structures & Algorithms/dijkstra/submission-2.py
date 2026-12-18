class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        mydict=defaultdict(list) #
        for source,desti,weight in edges:
            mydict[source].append([desti,weight])
        
        print(mydict)

        minheap=[[0,src]] # list of list [weight,src]
        shortest={}
        while minheap:
            w1,n1=heapq.heappop(minheap)
            if n1 in shortest:
                continue
            shortest[n1]=w1

            for n2,w2 in mydict[n1]:
                if n2 not in shortest:
                    heapq.heappush(minheap,[w1+w2,n2])
        
         # Fill in missing nodes
        for i in range(n):
            if i not in shortest:
                shortest[i] = -1
        return shortest

