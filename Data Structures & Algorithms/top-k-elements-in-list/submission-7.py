class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count = {}

        freq = [[] for _ in range(len(nums)+1)] # at most n elements

        for num in nums:
            count[num] = 1 + count.get(num, 0)

        for key, v in count.items():
            freq[v].append(key)


        result = []
        for freq_list in reversed(freq):
            for element in freq_list:
                result.append(element)
                if len(result)==k:
                    return result
