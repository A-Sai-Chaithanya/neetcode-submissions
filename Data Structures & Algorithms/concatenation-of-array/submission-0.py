class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        nums_len = len(nums)
        ans = [0] * nums_len * 2
        for idx in range(nums_len):
            ans[idx] = nums[idx]
            ans[idx + nums_len] = nums[idx]
        return ans