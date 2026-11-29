class Solution:
    def isPalindrome(self, x: int) -> bool:
        return str(x) == str(x)[::-1]  # Compare original string with reversed version

