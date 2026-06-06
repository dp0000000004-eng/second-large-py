class Solution:
    def secondLargest(self, nums):
        if len(nums) < 2:
            return None
        
        
        num1 = nums[0]
        num2 = nums[0]
        for i in range(0, n):
            if nums[i] > num1:
                num1 = (nums[i])
            elif nums[i] > num2 and nums[i] < num1:
                num2 = num1
                num1 = nums[i]
        if num2 < num1:
            return num2
        elif num1 < num2:
            return num1
    

nums = [2, 4, 6, 3, 8]
n = len(nums)

solution = Solution()
second_largest = solution.secondLargest(nums)
print(second_largest)