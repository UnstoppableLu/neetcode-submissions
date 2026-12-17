class Solution:

    def encode(self, strs: List[str]) -> str:

        #the key to encoding is keeping count of each string length
        # add a delimiter between the number and the string
        encoded = ""
        for s in strs:
            encoded+=str(len(s))+'@'+s

        return encoded

    def decode(self, s: str) -> List[str]:

        strs, i = [], 0

        # decoding is the tricky part because we make use of pointers

        while i < len(s):
            j = i
            while s[j] != '@':
                j+=1
            length = int(s[i:j])
            strs.append(s[j+1:j+1+length])
            i = j+1+length    
        return strs