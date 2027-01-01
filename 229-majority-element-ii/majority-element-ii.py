class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        c1=0
        c2=0
        a=0
        b=0
        for x in nums:
            if x==a:
                c1+=1
            elif x==b:
                c2+=1
            elif c1==0:
                a=x
                c1=1
            elif c2==0:
                b=x
                c2=1
            else:
                c1-=1
                c2-=1
        res=[]
        if nums.count(a)>len(nums)//3:
            res.append(a)
        if b!=a and nums.count(b)>len(nums)//3:
            res.append(b)
        return res