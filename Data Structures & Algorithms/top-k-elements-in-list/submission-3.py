class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        buckets = [[] for _ in range(len(nums + 1))]
        count = {}

        for n in nums:
            count[n] = count.get(n, 0) + 1

        for num, cnt in count.items():
            buckets[cnt].append(num)

        res = []
        for i in range(len(buckets) -1, 0, -1):
            for j in buckets[i]:
                res.append(j)

                if len(res) == k:
                    return res