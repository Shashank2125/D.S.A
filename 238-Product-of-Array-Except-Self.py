class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n=len(nums)
        prefix_arr=[1]*n
        ans=[1]*n
        #building from left to right prefix
        for i in range(1,len(nums)):
            prefix_arr[i]=nums[i-1]*prefix_arr[i-1]
        right=1
        #building right to left 
        for i in range(n-1,-1,-1):
            ans[i]=prefix_arr[i]*right
            right*=nums[i]
        return ans


                


        