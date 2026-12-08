class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        write_idx = 0
        for read_idx in range(len(nums)):
            if nums[read_idx]!=0:
                nums[read_idx], nums[write_idx]= nums[write_idx], nums[read_idx]
                write_idx+=1
        return nums
