class Solution(object):
    def maxArea(self, height):
        n = len(height)
        r = n - 1
        l = 0
        max_vol = 0

        while l < r:
            max_vol = max(max_vol, min(height[l], height[r])*(r-l))
            if height[l] < height[r]:
                l += 1
            else:
                r -= 1

        return max_vol

        
        