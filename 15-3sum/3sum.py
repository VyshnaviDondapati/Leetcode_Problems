# Sorting + Two Pointers
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        result=[]
        n = len(nums)
        for i in range(n - 2):
            if nums[i] > 0: #base case
                break
            if i > 0 and nums[i] == nums[i - 1]: #skip duplicate value
                continue
            left = i + 1
            right = n - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total == 0:
                    result.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]: # skip repeated left elements
                        left += 1
                    while left < right and nums[right] == nums[right + 1]: #skip repeated right elements
                        right -= 1
                elif total < 0:
                    left += 1
                else:
                    right -= 1
        return result
        