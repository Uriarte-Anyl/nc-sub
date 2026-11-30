class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        nums_set = set(nums)
        longest = 0

        for i, n in enumerate(nums):
            if n - 1 in nums_set:
                continue
            current = 1
            while n + 1 in nums_set:
                current += 1
                n += 1
            longest = max(longest, current)
        return longest