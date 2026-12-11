class Solution:
    def luckyNumbers(self, matrix: list[list[int]]) -> list[int]:
        colmax=[]
        m=len(matrix)
        n=len(matrix[0])
        for i in range(0,n):
            colm=float('-inf')
            for j in range(0,m):
                if matrix[j][i]>colm:
                    colm=matrix[j][i]
            colmax.append(colm)
        ans=[]
        for i in range(0,m):
            rowm=float('inf')
            col=-1
            for j in range(0,n):
                if matrix[i][j]<rowm:
                    rowm=matrix[i][j]
            if rowm in colmax:
                ans.append(rowm)
        return ans