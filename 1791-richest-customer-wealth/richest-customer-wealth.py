class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        wealth=0
        for i in accounts:
            present_sum=sum(i)
            wealth=max(wealth,present_sum)
        return wealth
