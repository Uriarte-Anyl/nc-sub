class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        num_set = set(nums)
        longest = 0

        for n in nums:
            if n - 1 not in num_set:
                next_num = n + 1
                length = 1
                while next_num in num_set:
                    length += 1
                    next_num += 1
                if longest < length:
                    longest = length
        return longest
