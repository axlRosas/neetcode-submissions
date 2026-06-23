class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        number_groups={}
        if len(nums) == 1:
            return nums
        for num in nums:
            if num not in number_groups.keys():
                number_groups[num] = 0
            number_groups[num] += 1
        
        number_groups_descendente = dict(sorted(number_groups.items(), key=lambda item: item[1], reverse=True))
        result = list(number_groups_descendente.keys())
            
        return result[:k]
