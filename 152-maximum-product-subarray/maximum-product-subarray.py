class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        maxi=nums[0]
        mini=nums[0]
        res=nums[0]
        for x in range(1,len(nums)):
            i=nums[x]
            if i<0:
                mini,maxi=maxi,mini
            maxi=max(i,maxi*i)
            mini=min(i,mini*i)
            res=max(res,maxi)
        return res