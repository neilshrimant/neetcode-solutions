class Solution:
    def findMissingRanges(self, nums: List[int], lower: int, upper: int) -> List[List[int]]:
        if not nums:
            return [[lower, upper]]
            
        output : list[int[int]] = []

        if lower < nums[0]:
            output.append([lower, nums[0] - 1])

        for i in range(1, len(nums)):
            prev = nums[i - 1]
            curr = nums[i]

            if curr - prev > 1:
                output.append([prev+1, curr-1])
        
        if nums[-1] < upper:
            output.append([nums[-1] + 1, upper])
        
        return output
