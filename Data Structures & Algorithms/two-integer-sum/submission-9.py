class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        res = {}

        for cur, val in enumerate(nums):
            need = target - val
            if need in res:
                return [res[need], cur]
            else:
                res[val] = cur
        return []