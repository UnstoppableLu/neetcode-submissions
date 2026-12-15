class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # we can start by comparing the lengths of the strings
        if len(s) != len(t):
            return False #strings of different lengths are NOT anagrams

        # characteristics of an anagram points to hashmap
        # the key to this problem is comparing hashmaps which points to creating two hashmaps

        smap = {}
        tmap = {}

        #iterate through each string and keep track
        for char in s:
            smap[char] = 1 + smap.get(char, 0)
        for char in t:
            tmap[char] = 1 + tmap.get(char, 0)

        # we should have a populated dictionary where keys are characters and values are counts
        if smap == tmap:
            return True
        return False