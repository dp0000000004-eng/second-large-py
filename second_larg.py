class Solution:
    def secondLargest(self, nums):
        largest = nums[0]
        second_largest = nums[0]
        for i in range(0, n):
            if nums[i] > largest:
                largest = (nums[i])
            elif nums[i] > second_largest and nums[i] < largest:
                second_largest = largest
                largest = nums[i]

        return second_largest
    

nums = [2, 4, 6, 3, 8]
n = len(nums)

solution = Solution()
second_largest = solution.secondLargest(nums)
print(second_largest)