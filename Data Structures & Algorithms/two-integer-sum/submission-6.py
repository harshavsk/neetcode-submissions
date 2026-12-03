class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ans = {}
        for i,n in enumerate(nums):
            diff = target-n
            if n in ans:
                return [ans[n],i]
            ans[diff]=i