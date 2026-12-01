class Solution:
    def isPalindrome(self, x: int) -> bool:

        if x<0:
            return False
        real=x
        rev=0
        while x>0:
            last=x%10
            rev=rev*10+last
            x //=10

        return real == rev


        return str(x)==str(x)[::-1]