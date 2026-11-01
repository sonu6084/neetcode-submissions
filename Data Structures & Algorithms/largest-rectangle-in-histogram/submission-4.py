class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        maxArea = 0
        heights.append(0)
        for i,n in enumerate(heights):
            start = i
            while stack and n < stack[-1][1] :
                index, height = stack.pop()
                maxArea = max(maxArea,height*(i - index))
                start = index  

            stack.append([start,n])
            

        return maxArea
