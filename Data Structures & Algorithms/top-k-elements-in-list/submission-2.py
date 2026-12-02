class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        #special array where index corresponds to frequency
        #each list has elements with that frequency
        freq = [[] for i in range(len(nums) + 1)]

        # keep count of each key
        for num in nums:
            count[num] = 1 + count.get(num, 0)

        for c, v in count.items():
            freq[v].append(c)
        
        res = []
        for i in range(len(freq) - 1, 0, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res