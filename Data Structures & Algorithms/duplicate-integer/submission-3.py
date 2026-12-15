class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #this one is simple and has different approaches
        #we can use sets to our advantage
        copy = set(nums)
        return len(copy) != len(nums)