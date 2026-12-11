class Solution:
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        m=len(matrix)
        n=len(matrix[0])
        r=[]
        for i in range(n):
            res=[]
            for j in range(m):
                res.append(matrix[j][i])
            r.append(res)
        return r