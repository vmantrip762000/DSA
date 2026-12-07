class Solution:
    def isAlphaNum(self, c):
        return ((48<=ord(c)<=57) or (97<=ord(c)<=122))

    def isPalindrome(self, s: str) -> bool:
        p1 = 0
        p2 = len(s) - 1
        s = s.lower()
        while p1 < p2:
            if self.isAlphaNum(s[p1]) == False:
                p1 += 1
                continue
            if self.isAlphaNum(s[p2]) == False:
                p2 -= 1
                continue
            if s[p1] != s[p2]:
                return False
            p1+=1
            p2-=1
        return True

        