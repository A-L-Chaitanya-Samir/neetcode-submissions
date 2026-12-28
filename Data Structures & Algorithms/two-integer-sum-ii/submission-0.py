class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0 
        right = len(numbers)-1#access last element

        while right > left : #condition
            total = numbers[left] + numbers[right]
            if target == total:
                return [left + 1,right + 1]#1 indexed are required, python-0 indexed     
            elif total < target :
                left += 1
            else:
                right -= 1
        return[]
