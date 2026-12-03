class Solution(object):
    def sumAndMultiply(self, n):
        """
        :type n: int
        :rtype: int
        """
        s=str(n)
        ans=""
        total=0
        for char in s:
            if char!="0":
                ans+=char
                total+=int(char)
        x=int(ans) if ans else 0
        return x*total

        