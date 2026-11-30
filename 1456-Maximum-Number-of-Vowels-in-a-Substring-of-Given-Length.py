class Solution(object):
    def maxVowels(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        S="aeiouAEIOU"
        vowel=0
        #first window
        for i in range(k):
            if s[i] in S:
                vowel+=1
        maximum=vowel
        #sliding window from k
        for i in range(k,len(s)):
            #removing uncessary character from window and
            #if it is vowel removing it from vowel count
            if s[i-k] in S:
                vowel-=1
            #iterating to check vowels in current window
            if s[i] in S:
                vowel+=1
            #creating maximum vowel in k window
            maximum=max(maximum,vowel)
        return maximum

        