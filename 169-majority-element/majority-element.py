class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        c=0
        res=0
        for x in nums:
            if c==0:
                res=x
            if x==res:
                c+=1
            else:
                c-=1
        return res