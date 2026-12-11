class Solution:
    def matrixReshape(self, mat: List[List[int]], r: int, c: int) -> List[List[int]]:
        res=[]
        m=len(mat)
        n=len(mat[0])
        if m*n!=r*c:
            return mat
        for i in range(m):
            for j in range(n):
                res.append(mat[i][j])
        temp=[]
        for i in range(0,r*c,c):
            temp.append(res[i:i+c])
        return temp