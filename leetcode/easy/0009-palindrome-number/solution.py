class Solution:
    def isPalindrome(self, x: int) -> bool:
        n = abs(x)
        temp = n
        rev = 0

        if x < 0:
            return False
        
        while n!=0:
            rev = rev*10 + n%10
            n//=10
        return True if rev == temp else False