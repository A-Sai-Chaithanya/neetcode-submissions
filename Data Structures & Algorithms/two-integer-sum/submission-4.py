class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_dict = {}
        for i in range(len(nums)):
            if nums[i] not in nums_dict:
                nums_dict[nums[i]] = []
            nums_dict[nums[i]].append(i)
        
        sorted_nums = sorted(nums)
        start, end = 0, len(nums) - 1
        while start < end:
            temp_sum = sorted_nums[start] + sorted_nums[end]
            if temp_sum > target:
                end -= 1
            elif temp_sum < target:
                start += 1
            else:
                break
        
        num_1, num_2 = sorted_nums[start], sorted_nums[end]
        i,j = nums_dict[num_1].pop(0), nums_dict[num_2].pop(0)
        return [i,j] if i < j else [j,i]
