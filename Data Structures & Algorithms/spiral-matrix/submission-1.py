class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:


        mylist=[]
        rowBegin=0
        rowEnd=len(matrix)-1
        colBegin=0
        colEnd=len(matrix[0])-1


        while rowBegin<=rowEnd and colBegin<=colEnd:

            #right
            for i in range(colBegin,colEnd+1):
                mylist.append(matrix[rowBegin][i])
                
            rowBegin +=1
            
            #down
            for row in range(rowBegin,rowEnd+1):#2,
                mylist.append(matrix[row][colEnd])
                
            colEnd -=1
            
            if rowBegin<=rowEnd:
                for col in range(colEnd,colBegin-1,-1):#2,
                    mylist.append(matrix[rowEnd][col])
                
            rowEnd -=1
            
            
             #down
            if colBegin<=colEnd:
                for row in range(rowEnd,rowBegin-1,-1):
                    mylist.append(matrix[row][colBegin])
                
            colBegin +=1

            
        
        return mylist
