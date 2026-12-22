class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        max_val = 101
        count = 0
        for i in range(len(nums)):
            if nums[i] == val:
                nums[i] = max_val
                count += 1
        nums.sort()
        return len(nums) - count
        
            