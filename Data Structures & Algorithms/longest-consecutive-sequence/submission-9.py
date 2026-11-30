class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        longest = 0
        total = len(s)

        for n in s:
            if n - 1 not in s and n + longest in s:   # shortcut 1
                length = 1
                while n + length in s:
                    length += 1
                if length > longest:
                    longest = length
                    if longest * 2 >= total:           # shortcut 2
                        break
        return longest