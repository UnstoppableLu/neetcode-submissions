class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        #use bucket sort

        count = {} #this dictionary keeps count of each element 
        for num in nums:
            count[num] = 1 + count.get(num, 0)

        freq = [[] for i in range(len(nums) + 1)] #an array to keep frequency of elements; avoids sorting
        for i, j in count.items():
            freq[j].append(i)

        res = []
        #iterate through freq list in descending order
        for i in range(len(freq) - 1, 0, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res