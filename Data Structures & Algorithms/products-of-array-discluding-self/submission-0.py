class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n=len(nums)
        left=[1]*n
        right=[1]*n
        for i in range(len(nums)):
            pivot_right = len(nums) - 1 - i
            if i==0:
                left[i]=1
                right[pivot_right] = 1
                continue;
            # if i==len(nums)-1:
            #     left[i] = left[i-1] * nums[i-1]
            #     right[pivot_right]= right[pivot_right + 1] * nums[pivot_right + 1]
            #     continue;

            left[i] = left[i-1] * nums[i-1]
            right[pivot_right] = right[pivot_right + 1] * nums[pivot_right + 1]
        
        result = [x * y for x, y in zip(left, right)]
        return result


