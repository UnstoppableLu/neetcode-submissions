class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        hmap = {} #empty hashmap

        for num in nums:
            hmap[num] = 1 + hmap.get(num, 0)
        
        for i in hmap.values():
            if i != 1:
                return True
        return False