class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        maxArea = 0
        for i,h in enumerate(heights):
            if not stack or stack[-1][0]<=h:
                pass
            else:
                end = stack[-1][2]
                while stack and stack[-1][0]>h:
                    height, s, e = stack.pop()
                    maxArea = max(maxArea, (end-s)*height)
            if stack:
                stack.append((h,stack[-1][2],i+1))
            else:
                stack.append((h,0,i+1))
        
        maxIdx = len(heights)

        for i in range(len(stack)-1,-1,-1):
            maxArea = max(maxArea, stack[i][0]*(maxIdx-stack[i][1]))
        
        return maxArea



