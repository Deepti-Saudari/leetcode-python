class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        k=""
        for ch in s.lower():
            if ch.isalnum():
                k+=ch
        l=0
        r=len(k)-1
        while l<r:
            if k[l]!=k[r]:
                return False
            l+=1
            r-=1
        return True

        