'''
nums[i] = i + 1
nums[0] = 1 if 1 in nums
'''
class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        for i in range(len(nums)):
            if nums[i] <= 0:
                continue
            else:
                while nums[i] > 0 and nums[i] != i + 1 and nums[i] <= len(nums) and nums[nums[i] - 1] != nums[i]:
                    num = nums[i]
                    idx = num - 1

                    if nums[idx] == nums[i]:
                        continue

                    nums[idx], nums[i] = nums[i], nums[idx]
            
        for i in range(1, len(nums) + 1):
            if nums[i - 1] != i:
                return i
        
        # return len(nums) + 1