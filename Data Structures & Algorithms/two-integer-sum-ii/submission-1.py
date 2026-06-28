class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        i = 0
        pivot_right = len(numbers) - 1 - i
        left = numbers[i]
        right = numbers[pivot_right]
        while left < right:
            current_sum = numbers[i] + numbers[pivot_right]

            if current_sum == target:
                return [i + 1, pivot_right + 1]
            elif current_sum > target:
                pivot_right -= 1
            else:
                i += 1
