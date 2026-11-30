class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        unique = set(nums)
        sequence = 0

        for n in nums:
            if n - 1 not in unique:
                nextNum = n + 1
                length = 1

                while nextNum in unique:
                    length += 1
                    nextNum += 1
                sequence = max(sequence, length)
        return sequence