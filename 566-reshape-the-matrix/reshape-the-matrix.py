class Solution:
    def matrixReshape(self, mat: List[List[int]], r: int, c: int) -> List[List[int]]:
        m=len(mat)
        n=len(mat[0])
        res=[[0]*c for i in range(r)]
        if m*n!=r*c:
            return mat
        else:
            for i in range(m*n):
                res[i//c][i%c]=mat[i//n][i%n]
        return res