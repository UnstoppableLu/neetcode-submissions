class Solution:

    def encode(self, strs: List[str]) -> str:
        lengths = [] #array to keep track of word lengths

        #iterate through the list; keep track of lengths for encoding
        for word in strs:
            lengths.append(str(len(word))) #tells us how long the word is when decoding
            lengths.append('@')
            lengths.append(word)
        
        encoded_string = ''.join(lengths)
        return encoded_string

    def decode(self, s: str) -> List[str]:
        strs, i = [], 0 #list and pointer to track where we are in the string

        while i < len(s): #ensures we don't go out of bounds
            j = i #second pointer tracks delimiter
            while s[j] != "@": # we know the delimiter
                j += 1
            length = int(s[i:j])
            strs.append(s[j+1:j+1+length])
            i = j+1+length
        return strs
