class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        next_red = 0

        next_blue = len(nums) - 1

        i = next_red
        while i < len(nums) and i <= next_blue:
            if nums[i] == 0:
                nums[next_red], nums[i] = nums[i], nums[next_red]
                next_red += 1
                i += 1
            elif nums[i] == 2:
                nums[next_blue], nums[i] = nums[i], nums[next_blue]
                next_blue -= 1
            else:
                i += 1

        