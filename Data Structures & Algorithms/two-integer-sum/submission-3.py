class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #nums.sort()
        for i in range(len(nums)):
            pivot=nums[i]
            for j in range(i,len(nums)):
                if j==i:
                    continue;
                if pivot + nums[j] == target:
                    return [i,j]
                
