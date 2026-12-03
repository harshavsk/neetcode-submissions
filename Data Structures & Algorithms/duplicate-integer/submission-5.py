class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashm = set()
        for num in nums:
            if num in hashm:
                return True
            hashm.add(num)
        return False