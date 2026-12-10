class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        clean_string = "".join(char for char in s if char.isalnum())
        return clean_string.lower() == clean_string[-1::-1].lower()