class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        first = 0
        last = len(numbers) - 1
        while(first<last):
            sum_check = numbers[last] + numbers[first]
            if sum_check>target:
                last-=1
            elif sum_check<target:
                first+=1
            else:
                return [first+1, last+1]
        