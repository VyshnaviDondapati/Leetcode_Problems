class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        i = 0
        j = 0
        while i < len(nums):
            if j < 2  or nums[i] != nums[j-2]:
                nums[j] = nums[i]
                j+=1
            i+=1
        return j