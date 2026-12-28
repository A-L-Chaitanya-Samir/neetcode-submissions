class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0 
        right = len(heights)-1
        max_array =0
        while left < right :
            if heights[left]<heights[right] :
                current_array = (right-left)*min(heights[left],heights[right])
                max_array = max(max_array,current_array)
                left += 1
            elif heights[left]>heights[right]:
                current_array = (right-left)*min(heights[left],heights[right])
                max_array = max(max_array,current_array)
                right -=1
            else:
                current_array = (right - left)*min(heights[left],heights[right])
                max_array = max(max_array,current_array)
                left +=1
        return max_array
