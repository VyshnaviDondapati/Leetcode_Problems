class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        n = len(nums)
        # k = no.of rotations
        # n = no.of elements
        # removes unnecessary complete rotations
        k = k % n 
        def reverse(left, right):
            while left < right:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1
                right -= 1
        reverse(0, n-1)
        reverse(0, k-1)
        reverse(k, n-1)
# Alternate
'''class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        k = k % len(nums)
        nums[:] = nums[-k:] + nums[:-k]'''
        