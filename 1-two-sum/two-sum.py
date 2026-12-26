class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        #The enumerate() function provides both the index and the value of each element.
        for i,num in enumerate(nums):
            result = target - num
            if result in seen:
                return[seen[result], i]

            seen[num]=i
        