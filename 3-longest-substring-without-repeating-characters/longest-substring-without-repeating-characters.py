class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        f  = set()
        m = 0 
        l =0
        for r in range(len(s)):
            while s[r] in f:
                f.remove(s[l])
                l+=1
            f.add(s[r])
            m = max(m , r-l +1)
        return m


