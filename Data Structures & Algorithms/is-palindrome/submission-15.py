class Solution:

    def isAlphaNumeric(self, c):
        if ((48<=ord(c)<=57) or
            (67<=ord(c)<=122)):
                return True
        else:
            return False
    


    def isPalindrome(self, s: str) -> bool:
        
        
        p1 = 0
        p2 = len(s) - 1
        s = s.lower()
        while p1 < p2:
            first = s[p1]
            last = s[p2]
            if self.isAlphaNumeric(first) == False:
                p1 += 1
                continue
            if self.isAlphaNumeric(last) == False:
                p2 -= 1
                continue
            if s[p1] != s[p2]:
                return False
            p1 += 1
            p2 -= 1
        return True
        