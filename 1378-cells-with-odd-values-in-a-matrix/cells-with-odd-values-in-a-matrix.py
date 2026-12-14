class Solution:
    def oddCells(self, m: int, n: int, indices: list[list[int]]) -> int:
        count=0
        r=[0]*m
        c=[0]*n
        for row,col in indices:
            r[row]+=1
            c[col]+=1
        for i in range(m):
            for j in range(n):
                if (r[i]+c[j])%2!=0:
                    count+=1
        return count