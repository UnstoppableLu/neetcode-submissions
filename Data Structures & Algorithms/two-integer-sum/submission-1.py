class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # I know the key to this problem is calculating the difference 
        # between the target and the elements in the list

        # if I remember correctly, the elements are the keys and the indices are the values

        # we iterate through the array 
        # at each element we calculate the difference and ask if it's in the array

        # if yes, return indices; otherwise add element and index to dictionary

        hashmap = {}

        for i, num in enumerate(nums):
            diff = target - num
            if diff in hashmap:
                return [hashmap[diff], i]
            hashmap[num] = i