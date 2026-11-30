class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        num_set = set(nums)
        longest = 0

        for n in nums:
            if n - 1 in num_set:
                continue

            current = 1
            while n + 1 in num_set:
                current += 1
                n += 1
            if longest < current:
                longest = current
        return longest

