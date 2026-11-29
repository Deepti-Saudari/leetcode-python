class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        x={}
        y={}
        for ch in s:
            x[ch]=x.get(ch,0)+1
        for ch in t:
            y[ch]=y.get(ch,0)+1
        return x==y

        