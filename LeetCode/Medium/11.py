"""You are given an integer array height of length n. There are n vertical lines drawn such that the two endpoints of the ith line are (i, 0) and (i, height[i]).

Find two lines that together with the x-axis form a container, such that the container contains the most water.

Return the maximum amount of water a container can store.

Notice that you may not slant the container."""
class Solution:
    def maxArea(self, height: list[int]) -> int:
        start = 0
        end = len(height)-1
        max_water  = 0
        while(start<end):
            curr_area = min(height[start],height[end])*(end-start)
            if curr_area > max_water:
                max_water = curr_area
            if height[start] < height[end]:
                start+=1
            else:
                end-=1
        return max_water
print(Solution().maxArea([2,3,4,5,18,17,6]))