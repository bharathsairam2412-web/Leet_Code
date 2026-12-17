class Solution:
    def reverse(self, x: int) -> int:
        rev,sign=0,1
        if x<0:
            sign=-1
            x=abs(x)
        while x>0:
            digit = x%10
            if rev > (2**31 - 1)//10 or (rev == (2**31 - 1)//10 and digit > 7):
                return 0
            rev = rev * 10 + digit
            x//=10
        return rev*sign
        