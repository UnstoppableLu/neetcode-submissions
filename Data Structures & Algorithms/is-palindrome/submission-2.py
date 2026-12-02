class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        #first we need to strip any nonalphanumeric chars

        cleanS = "".join(filter(str.isalnum, s))
        cleanS = cleanS.lower()
        #convert this string to a list
        l = list(s)

        #use two pointers
        left, right = 0, len(s) - 1

        while left < right:

            #swap chars
            l[left], l[right] = l[right], l[left]
            left+=1
            right-=1

        palin = "".join(filter(str.isalnum, l))
        palin = palin.lower()

        if palin != cleanS:
            return False
        return True