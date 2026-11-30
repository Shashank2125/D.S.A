class Solution(object):
    def moveZeroes(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        #moving zeroes to last intuition is that moving zeroes to the end
        #where iterating such that the zeroes in front and middle goes to last
        #so we have to take two pointer one pointer i  and j i should be moving whenever it encounters zero switch with j then j-=1 and i+=1 i is from front j from back
        j=0
        for i in range(len(nums)):
            #creating arr=[0,1,0,3,12]->[1,3,12,3,12]
            if nums[i]!=0:
                nums[j]=nums[i]
                j+=1
        #after all the swapping j will be at 3 so make all the element from 3 ->n 0
        while j<len(nums):
            nums[j]=0
            j+=1
        return nums
