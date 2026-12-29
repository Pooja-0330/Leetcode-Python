class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        res=[]
        maxcandy=max(candies)
        for i in range(0,len(candies)):
            if candies[i]+extraCandies>=maxcandy:
                res.append(True)
            else:
                res.append(False)
        return res