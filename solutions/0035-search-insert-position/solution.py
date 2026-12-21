class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            # Target found
            if nums[mid]==target:
                return mid
            # Target is larger than middle value
            elif target > nums[mid]:
                left=mid+1
            # Target is smaller than middle value
            else:
                right=mid-1
        return left
