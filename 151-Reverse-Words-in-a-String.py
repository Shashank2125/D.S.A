class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        s=s.strip()
        s=s.split()
        s_rev=""
        for i in range(len(s)-1,-1,-1):
            s_rev=s_rev+s[i]+" "
        return s_rev.strip()


        